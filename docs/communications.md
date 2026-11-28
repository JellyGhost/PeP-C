# PeP-C Communication Protocol
## 1. Overview

PeP-C uses a TCP connection over the local network to facilitate communication between the handheld Raspberry Pi and the Windows companion application.

Messages are formatted as JSON and transmitted using newline-delimited JSON (NDJSON). This provides a simple and consistent communication format for requests, responses, and connection management.

The communication system is designed to support simultaneous requests, automatic reconnection, and basic authentication while keeping implementation complexity low.

## 2. Connection

### 2.1 Connection Structure

PeP-C maintains one persistent TCP connection between the handheld and companion applications.

Both applications use this connection for:

- Requests and responses

- Authentication

- Connection health checks

- Command acknowledgments

- Error reporting

A new TCP connection is established when the handheld connects or reconnects to the companion.

### 2.2 Authentication

Authentication occurs once when a TCP connection is established.

Both applications use a shared password configured locally.

Normal communication begins only after successful authentication.

## 3. Message Format

### 3.1 Encoding and Delimitation

All messages must:

- Be valid JSON objects.

- Use UTF-8 encoding.

- End with a newline character (\n).

- Be processed as independent messages.

TCP does not preserve message boundaries. Receivers must account for messages being split across multiple reads or multiple messages arriving in one read.

### 3.2 Message Types

Every message must contain a type field identifying its general purpose.

Supported message types include:
|**Type**|**Purpose**|
|---|---|
|`request`|Requests an operation or information from the other application|
|`response`|Responds to a previous request|
|`heartbeat`|Checks connection health|
|`error`|Reports a communication or processing error|

### 3.3 Request IDs

Requests use incrementing integer IDs.

Each new connection session begins its request counter at 1. Every subsequent request receives the next available ID.

Responses use the same ID as their corresponding request.

This allows multiple requests to remain outstanding simultaneously and responses to be processed regardless of arrival order.

## 4. Request Handling

### 4.1 Simultaneous Requests

The handheld may have multiple outstanding requests at the same time.

Each request is tracked independently using its unique ID.

Responses may arrive in a different order than the requests were sent. The receiving application must match each response to its corresponding request.

### 4.2 Request Timeouts

Requests have a defined timeout period.

When a request times out:

1. Its ID is marked as expired

2. The application reports the timeout

3. Any subsequent response with that ID is ignored

4. The expired response cannot update the interface

This prevents delayed responses from displaying outdated information.

### 4.3 Unknown Response IDs

Responses containing IDs that are not currently pending are discarded and logged as warnings.

An unknown response ID does not automatically terminate the connection.

## 5. Error Handling

### 5.1 Malformed Messages

If a received message contains invalid JSON, the application logs the error and discards the affected message.

Communication continues normally.

### 5.2 Unsupported Actions

If an application receives a request for an unsupported action, it returns a structured error response.

For example, an unsupported action may use the error code `unsupported_action`.

### 5.3 Disconnected State

PC-dependent actions are rejected immediately when the handheld is disconnected.

Commands are not queued for execution after reconnection.

This prevents commands issued while disconnected from unexpectedly executing later.

## 6. Connection Monitoring

### 6.1 Heartbeats

The handheld and companion use dedicated heartbeat messages to verify connection health.

Heartbeats are separate from ordinary application requests and responses.

## 6.2 Connection Loss

The handheld monitors connection health and determines when the companion is no longer responsive.

The existing connection-monitoring configuration uses a 2-second interval and considers the companion disconnected after three consecutive failed checks.

## 6.3 Reconnection

When the connection is lost, the handheld attempts to reconnect automatically.

The reconnection interval is configurable through the handheld's settings.

A successful reconnection begins a new connection session, including a new authentication handshake and request ID sequence.

## 7. Command Acknowledgments

A command acknowledgment confirms that the companion received the command.

It does not necessarily confirm that the requested operation was successfully completed.

Where available, execution results should be reported separately from receipt acknowledgments.

This distinction is particularly important for operations that take time or whose completion cannot be immediately verified.

## 8. Security

PeP-C uses a shared password configured on both applications.

Authentication is performed once per connection session.

Credentials must be stored in local configuration and excluded from version control.

The initial implementation is intended for use on a trusted local network.

9. Version 1 Scope

The initial communication implementation supports:

- Persistent TCP connections

- UTF-8 newline-delimited JSON

- Request and response messages

- Incrementing integer request IDs

- Simultaneous outstanding requests

- Request timeout handling

- Authentication handshakes

- Heartbeat monitoring

- Automatic reconnection

- Structured error responses

Features such as USB communication, remote desktop streaming, and more advanced security mechanisms are outside the initial communication scope.

## 10. Future Considerations

The protocol may be expanded in later versions to support:

- Additional authentication mechanisms.

- More advanced connection diagnostics.

- Additional message types and operations.

These features are not requirements for version 1.