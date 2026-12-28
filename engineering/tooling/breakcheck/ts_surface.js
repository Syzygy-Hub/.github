#!/usr/bin/env node
// Compare the exported TypeScript surface of two built packages.
// usage: node ts_surface.js OLD_PACKAGE_DIR NEW_PACKAGE_DIR   (both already built)
const path = require('path'), fs = require('fs');
const ts = require(require.resolve('typescript', { paths: [path.resolve(process.argv[3])] }));

function entries(dir) {
  const pkg = require(path.join(dir, 'package.json')), out = {};
  const exp = pkg.exports && typeof pkg.exports === 'object' ? pkg.exports : { '.': { types: pkg.types || pkg.typings } };
  for (const [key, v] of Object.entries(exp)) {
    const t = typeof v === 'string' ? v : v.types || (v.import && v.import.types) || (v.default && v.default.types);
    const file = t || (typeof v === 'string' ? v : v.default);
    if (!file || key.endsWith('package.json')) continue;
    out[key] = path.join(dir, file.replace(/\.js$/, '.d.ts'));
  }
  return out;
}

function surface(dir) {
  const files = entries(dir), out = new Map();
  const program = ts.createProgram(Object.values(files), { strict: true, skipLibCheck: true, noEmit: true, moduleResolution: ts.ModuleResolutionKind.Node10, target: ts.ScriptTarget.ES2022, jsx: ts.JsxEmit.Preserve });
  const c = program.getTypeChecker();
  const flags = ts.TypeFormatFlags.NoTruncation | ts.TypeFormatFlags.UseFullyQualifiedType | ts.TypeFormatFlags.WriteArrowStyleSignature;
  const str = (t, n) => c.typeToString(t, n, flags).replace(/import\("[^"]*"\)\./g, '');
  const sigs = (t, n) => [...t.getCallSignatures().map((s) => ['call', s]), ...t.getConstructSignatures().map((s) => ['new', s])].map(([k, s]) => ({
    k,
    params: s.getParameters().map((p) => { const d = p.valueDeclaration; return { type: str(c.getTypeOfSymbolAtLocation(p, d || n), n), optional: !!(d && (d.questionToken || d.initializer || d.dotDotDotToken)) }; }),
    ret: str(s.getReturnType(), n),
  }));
  const shape = (t, n) => { const s = sigs(t, n); return s.length ? { sigs: s } : { text: str(t, n) }; };
  for (const [key, file] of Object.entries(files)) {
    const sf = program.getSourceFile(file);
    if (!sf) throw new Error('missing entry ' + file);
    const mod = c.getSymbolAtLocation(sf);
    for (let sym of c.getExportsOfModule(mod)) {
      const name = key + ' ' + sym.getName();
      if (sym.flags & ts.SymbolFlags.Alias) sym = c.getAliasedSymbol(sym);
      const decl = (sym.declarations || [])[0], item = { members: new Map() };
      if (sym.flags & (ts.SymbolFlags.Value)) item.value = shape(c.getTypeOfSymbolAtLocation(sym, decl), decl);
      // A version constant's literal ('3.5.0') changes with every release; only its being a string matters.
      if (item.value && /VERSION/.test(sym.getName()) && /^"\d+\.\d+\.\d+"$/.test(item.value.text || '')) item.value = { text: 'string' };
      if (sym.flags & (ts.SymbolFlags.Interface | ts.SymbolFlags.Class | ts.SymbolFlags.TypeAlias | ts.SymbolFlags.Enum)) {
        const t = c.getDeclaredTypeOfSymbol(sym);
        item.kind = sym.flags & ts.SymbolFlags.Class ? 'class' : sym.flags & ts.SymbolFlags.Interface ? 'interface' : sym.flags & ts.SymbolFlags.Enum ? 'enum' : 'type';
        if (t.isUnion()) item.union = new Set(t.types.map((u) => str(u, decl)));
        else {
          for (const p of c.getPropertiesOfType(t)) {
            const d = p.valueDeclaration || (p.declarations || [])[0];
            if (d && ts.getCombinedModifierFlags(d) & ts.ModifierFlags.Private) continue;
            if (p.getName().startsWith('#') || p.getName().startsWith('__#')) continue;
            item.members.set(p.getName().replace(/@\d+$/, ''), { optional: !!(p.flags & ts.SymbolFlags.Optional), ...shape(c.getTypeOfSymbolAtLocation(p, d || decl), d || decl) });
          }
          if (item.kind === 'type') item.self = shape(t, decl);
        }
      }
      out.set(name, item);
    }
  }
  return out;
}

// New covers old when it is identical, or only adds optional trailing parameters.
function covers(o, n) {
  if (o.text !== undefined) return o.text === n.text;
  if (!n.sigs) return false;
  return o.sigs.every((a) => n.sigs.some((b) => a.k === b.k && a.ret === b.ret && b.params.length >= a.params.length &&
    a.params.every((p, i) => b.params[i].type === p.type && (!p.optional || b.params[i].optional)) &&
    b.params.slice(a.params.length).every((p) => p.optional)));
}

const [oldDir, newDir] = process.argv.slice(2).map((d) => path.resolve(d));
const old = surface(oldDir), neu = surface(newDir), bad = [];
if (!old.size) { console.error('nothing to compare, refusing to pass'); process.exit(2); }
for (const [name, o] of old) {
  const n = neu.get(name);
  if (!n) { bad.push('removed export ' + name); continue; }
  if (o.value && !(n.value && covers(o.value, n.value))) bad.push('changed value ' + name);
  if (o.kind && o.kind !== n.kind) bad.push(name + ': was ' + o.kind + ', now ' + n.kind);
  if (o.union) {
    const nu = n.union || new Set();
    for (const u of o.union) if (!nu.has(u)) bad.push(name + ': union lost ' + u);
    for (const u of nu) if (!o.union.has(u)) bad.push(name + ': union gained ' + u + ' (exhaustive switches break)');
  }
  if (o.self && !(n.self && covers(o.self, n.self))) bad.push('changed type ' + name);
  for (const [m, om] of o.members) {
    const nm = n.members.get(m);
    if (!nm) bad.push(name + '.' + m + ' removed');
    else if (!covers(om, nm) || (!om.optional && nm.optional)) bad.push(name + '.' + m + ' changed');
  }
  if (o.kind === 'interface') for (const [m, nm] of n.members) if (!o.members.has(m) && !nm.optional) bad.push(name + '.' + m + ': new required member (implementers break)');
}
bad.forEach((l) => console.log(l));
console.log(old.size + ' exports compared, ' + bad.length + ' breaking');
process.exit(bad.length ? 1 : 0);
