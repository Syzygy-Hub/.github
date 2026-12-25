<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# AI Contract Specification — v3.5.0

The contracts and behaviour of the four `syzygy-ai-*` repositories (iOS, Android, React Native, Flutter). The code is the source of truth; correct this document where they differ. Names follow each platform's idiom. Shared behaviour cases: [`ai.json`](../conformance/ai.json). Migration notes are in each repository's CHANGELOG.

`EmbeddingProvider`, `RAGProvider`, `MemoryManager` and `NamespacedMemoryManager` are unchanged from 3.0.0.

## Types
- Role: system, user, assistant, tool.
- ContentPart: Text(text) | Image(url OR base64 data + mimeType) | File(base64 data, mimeType, filename?) | Thinking(text, signature?).
- LLMMessage(role, parts, toolCalls[], toolCallResult?) with a convenience constructor from a plain string and a `text` accessor (joins Text parts only).
- ToolCall(id, name, arguments: JSON object, invalidArguments: string? = raw text when it cannot be parsed into an object; empty string parses as {}).
- ToolCallResult(toolCallId, content, isError).
- ToolDefinition(name, description, inputSchema: JSON object). AgentTool = definition + execute(arguments) -> ToolResult(output, isError, metadata) + requiresApproval=false + timeoutMs=30000.
- JSON: the existing JSONValue gets parse(string) and stringify, plus typed accessors (string, number, int, bool, array, object). Whole numbers serialise without ".0".
- ToolChoice: auto | none | required | tool(name). ResponseFormat: text | jsonObject | jsonSchema(name, schema, strict).
- LLMRequest(messages, model, temperature?, maxTokens?, topP?, stopSequences[], tools: [ToolDefinition] (not AgentTool), toolChoice?, responseFormat?, timeoutMs?, requestId?, correlationId?).
- TokenUsage(promptTokens, completionTokens, totalTokens, cachedPromptTokens?, reasoningTokens?).
- FinishReason: stop, length, toolCall, contentFilter, error, unknown. LLMResponse(content = joined text, parts, toolCalls[] (never null), finishReason?, rawFinishReason?, tokenUsage?, providerName?, modelName?, id?).

## Streaming (replaces LLMChunk and the empty StreamContract)
Events: TextDelta(text) | ThinkingDelta(text) | ToolCallStart(index,id,name) | ToolCallDelta(index, argumentsDelta) | ToolCallEnd(index, toolCall) | Usage(tokenUsage) | Done(response: the full LLMResponse).
Rules: exactly one Done and it is last. All ToolCallEnd events come before Done, in index order. Parallel tool calls are kept apart by index. An error makes the stream throw, with no Done. A stream that closes without a finish_reason throws stream_interrupted ("[DONE]" after a finish_reason, or close after it, is fine). Cancelling the consumer aborts the HTTP request.
LLMProvider: complete(request) -> LLMResponse; stream(request) -> stream of events.

## Errors
AIError: stable string `code`, message, status?, retryAfterMs?, cause (underlying error kept).
Codes: authentication, permission_denied, rate_limited, network, timeout, invalid_request, not_found, context_length_exceeded, provider, invalid_response, stream_interrupted, cancelled.
HTTP: 401 authentication; 403 permission_denied; 404 not_found; 408 timeout; 429 rate_limited (Retry-After seconds or HTTP date -> ms); error.code "context_length_exceeded" in the body -> context_length_exceeded; other 4xx invalid_request; 5xx provider; 3xx -> provider (never follow redirects, so the key is not leaked; where the platform cannot block them, document it). Unparseable 2xx body -> invalid_response. Messages must never contain the API key or request headers.

## OpenAICompatibleProvider
Config: baseUrl (includes /v1), apiKey as an async supplier that may return nothing, extra headers, providerName, timeoutMs=60000, maxTokensField="max_tokens", includeUsageInStream=true, allowInsecureHttp=false.
- POST {baseUrl}/chat/completions (trim a trailing slash). Authorization: Bearer only when the key is non-empty; re-read the supplier on every request. Plain http is rejected (invalid_request) unless the host is localhost, 127.0.0.1 or [::1], or allowInsecureHttp.
- Transport is injectable, with a built-in default. iOS URLSession; Android java.net.HttpURLConnection (stay a JVM library); Flutter dart:io HttpClient (document that web needs a custom transport); React Native XMLHttpRequest with onprogress (RN fetch cannot stream).
- Never log bodies or keys. No automatic retries.
Request mapping: model, messages; temperature, top_p, stop (omit when empty), maxTokensField; tools [{type:"function",function:{name,description,parameters}}]; tool_choice "auto"|"none"|"required"|{type:"function",function:{name}}; response_format {type:"json_object"} | {type:"json_schema",json_schema:{name,schema,strict}} (omit for text); stream:true + stream_options{include_usage:true}.
Messages: a single text part is sent as a string, several parts as an array. Image -> {type:"image_url",image_url:{url}} (data:<mime>;base64,<data>). File -> {type:"file",file:{filename,file_data:data URL}}. Thinking parts are not sent. Assistant tool calls -> tool_calls[{id,type:"function",function:{name,arguments: JSON string}}], content null when there is no text. Tool result -> {role:"tool",tool_call_id,content}.
Response: choices[0].message content / reasoning_content or reasoning (-> Thinking part) / tool_calls; finish_reason stop, length, tool_calls|function_call -> toolCall, content_filter, anything else -> unknown with rawFinishReason. usage.prompt_tokens, completion_tokens, total_tokens, prompt_tokens_details.cached_tokens, completion_tokens_details.reasoning_tokens. A top-level "error" object in a stream throws provider.
SSE: handle "data:" lines, ignore blanks and ":" comments, lines and multi-byte characters may be split across network chunks.

## Agent loop
Agent(provider, model, systemPrompt?, approve?: async (ToolCall)->bool) implements AgentProtocol.run(AgentRequest) -> AgentResult. Uses complete().
AgentRequest(input, tools[], history[] = earlier LLMMessages, maxSteps=10 (min 1), maxTotalTokens?, timeoutMs? for the whole run, metadata).
maxSteps = maximum number of model calls.
Per step: if the response has no tool calls -> stopReason completed (or length / contentFilter from the finish reason). If finishReason is length or contentFilter, do not run its tool calls. If this was the last allowed call, or total tokens reached maxTotalTokens, do not run them: stopReason maxSteps / tokenLimit. In every "not run" case add an error tool result per call so the transcript stays valid.
Otherwise run the calls one at a time in order. Unknown tool, invalid arguments, denied approval (requiresApproval with no approver is denied), timeout, or a throwing tool each become an isError tool result sent back to the model; the loop continues. Text sent for a throwing tool is "Tool execution failed" (do not send the exception text to the model).
Cancellation and provider errors propagate as AIError (cancelled / their code). Run timeout -> timeout.
AgentResult(finalAnswer = text of the last response, steps[], tokenUsage summed, stopReason: completed|maxSteps|tokenLimit|length|contentFilter, messages = full transcript without the system prompt).
AgentStep(toolCall, result, status: ok|error|denied|timeout|notFound|invalidArguments|skipped). Remove the old action/input fields.

## Behaviour details

1. timeoutMs: the whole call for complete; idle wait between data for stream.
2. Once a finish_reason has arrived, a later disconnect or idle timeout still ends with Done.
3. Events received before an error are delivered before the error.
4. No API key: leave any caller-supplied Authorization header in place. With a key: the key replaces it.
5. Invalid arguments are sent back to the model as {}.
6. A 2xx response to a stream request that is not SSE: invalid_response if nothing SSE was ever seen; stream_interrupted if events arrived and it closed without finish_reason.
7. context_length_exceeded only on 4xx other than 401/403/404/408/429.
8. Tool result texts, exactly: "Tool was not run", "Tool call was denied", "Tool execution timed out", "Tool execution failed", "Unknown tool: <name>", "Invalid tool arguments".
9. Default providerName: "openai-compatible".
10. Image/file with no filename: omit filename.
11. A cancelled agent run throws cancelled. A cancelled stream consumer stops receiving and the request is aborted; no Done.

## API keys

Never put a provider key inside an app: anyone can extract it. Production apps point `baseUrl` at their own server, which holds the key and checks the app user's login. A key in the app is only for local testing, or when each user enters their own.

## Platform limits

- React Native uses `XMLHttpRequest`, which cannot block redirects; they are rejected after the fact.
- Flutter web needs a custom transport.
