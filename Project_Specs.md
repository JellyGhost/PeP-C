# PeP-C Project Specification

**Project Name:** PeP-C
**Full Name:** PErsonal Pc Companion
**Version:** 1.0

## 1. Project Overview
### 1.1 Purpose

PeP-C (PErsonal Pc Companion) is a handheld device designed to interface with and remotely control a Windows PC.

The device will use a Raspberry Pi Zero 2 W to provide a touchscreen interface, physical controls, system monitoring, and remote PC functionality.

A separate Windows companion application will handle PC-side operations and communicate with the Raspberry Pi over a local Wi-Fi network.

PeP-C is intended primarily for personal use, potentially extending to a small number of other users (most likely limited to friends).

### 1.2 Project Goals

The primary goals of PeP-C are:

- Provide convenient access to PC information

- Monitor system performance and hardware information

- Provide basic remote PC controls

- Support remote PC startup via WoL

- Maintain a lightweight and relatively simple software architecture

## 2. Hardware

### 2.1 Primary Hardware

- Raspberry Pi Zero 2 W

- 7-inch touchscreen display

- Analog Hall-effect joysticks

- Physical buttons

- Battery system

- Wi-Fi

### 2.2 Hardware Considerations

The Raspberry Pi Zero 2 W has limited processing power and memory.

Software therefore should:

- Minimize unnecessary background processes

- Avoid resource-intensive libraries

- Keep graphics rendering efficient

- Limit unnecessary network communication

- Avoid excessive memory usage

## 3. Software Architecture

### 3.1 General Architecture

PeP-C consists of two independent Python applications.

**PeP-C Handheld**: Runs on the Raspberry Pi and provides the user interface and input handling.

**PeP-C Companion**: Runs on Windows and handles PC-side functionality.

Both applications will be organized into modules with clearly defined responsibilities.

No centralized plugin framework or elaborate application-management system is required.

### 3.2 Handheld Application

The Raspberry Pi application is responsible for:

- Rendering the graphical interface

- Handling touchscreen input

- Handling physical controls

- Managing communication with Windows

- Displaying telemetry and PC information

- Sending remote commands

- Managing local configuration

### 3.3 Windows Companion

The Windows companion is responsible for:

- Collecting system telemetry

- Processing incoming commands

- Executing supported remote actions

- Providing media controls

- Handling mouse and keyboard input

- Providing PC information

- Supporting Wake-on-LAN configuration and discovery

The companion will run in the background and launch automatically with Windows.

A Windows system tray icon will provide basic status information and an option to exit the application.

### 3.4 Programming Languages

Both applications will initially use Python.

The language choice may be reconsidered after the first working prototype. Rewriting individual components or applications in another language is acceptable if practical limitations justify doing so.

### 3.5 Graphical Interface

The Raspberry Pi application will use Pygame.

The interface will:

- Run in full-screen kiosk mode

- Launch automatically when the Raspberry Pi boots

- Provide a deliberate maintenance exit

- Use a dark theme

- Prioritize touch-friendly layouts and controls

## 4. UI

### 4.1 Main Launcher

The main screen will provide access to four sections, with space available for later additions.

These sections will be:

- Telemetry

- Controls

- PC Status

- Settings

### 4.2 Telemetry

The Telemetry screen will display:

- CPU usage

- RAM usage

- GPU usage

- C: drive storage

- D: drive storage

- CPU temperature, where supported

- GPU temperature, where supported

- Network information

Unavailable hardware metrics should be identified as unavailable rather than causing application errors.

### 4.3 Controls

The Controls screen will support three categories.

**Media**

- Play/Pause

- Next track

- Previous track

- Volume up/down

- Mute

- Active media application information, where available

- Track information, where available

**System Power**

- Sleep

- Restart

- Shutdown

- Wake PC

Sleep will execute immediately. Restart and shutdown will require confirmation.

**Mouse and Keyboard**

- On-screen mouse controls

- Mouse clicks

- On-screen keyboard

- Basic text input

### 4.4 PC Status

The PC Status screen will display:

- Connection status

- PC name

- Last successful connection

- Windows version

- System uptime

- Current power state, where detectable

### 4.5 Settings

Initial settings will include:

- PC connection address and port

- Display brightness

- Audio volume

- Automatic reconnection behavior

- Telemetry refresh interval

The default telemetry refresh interval will be five seconds.

## 5. Communication

### 5.1 Communication Method

The Raspberry Pi and Windows companion will communicate using TCP sockets over the local network.

JSON will be used for message formatting.

Wi-Fi will be the only communication method implemented in v1.

The Windows PC will normally use Ethernet, communicating with the Pi over local network.

### 5.2 Connection Management

The handheld application will:

- Establish a connection with the Windows companion.

- Monitor connection availability independently of telemetry.

- Attempt automatic reconnection after disconnection.

- Display connection status.

- Disable PC-dependent controls when disconnected.

- Resume normal operation after reconnecting.

### 5.3 Connection Monitoring Defaults

|**Setting**|**Value**|
|---|---|
|Connection check interval|2 seconds|
|Failed checks before disconnect|3|
|Approximate disconnect detection|6 seconds|
|Automatic reconnection|Enabled|

All of these values are configurable in settings.

Connection monitoring must operate independently of telemetry requests.

### 5.4 Telemetry Communication

Telemetry will be requested by the handheld application rather than continuously transmitted.

The default refresh interval will be five seconds.

Users may adjust this interval through Settings.

### 5.5 Authentication

A simple shared password will be used to authenticate the handheld and Windows companion.

The password will be manually configured on both devices and stored in configuration files.

## 6. Remote PC Startup

### 6.1 Wake-on-LAN

PeP-C will support remotely starting the Windows PC via Wake-on-LAN.

The primary implementation will use the PC's Ethernet connection.

### 6.2 Configuration

PeP-C will attempt to automatically discover the necessary PC information when the Windows companion is running.

Manual configuration will be available as a fallback.

The required information will be stored locally on the handheld for future use.

Wake-on-LAN functionality depends on compatible hardware and appropriate firmware and operating-system configuration.

### 6.3 Startup Sequence

The intended process is:

- User requests PC startup through PeP-C.

- PeP-C sends a Wake-on-LAN signal.

- Windows PC begins starting.

- PeP-C waits for the companion application to become available.

- Normal communication resumes.

## 7. Configuration and Error Handling

### 7.1 Configuration Files

Both applications will use JSON configuration files.

Configuration handling should:

- Generate defaults when files are missing.

- Validate settings when loading.

- Fall back to safe defaults when configuration is invalid.

- Avoid hardcoding user-specific settings into source code.

### 7.2 Error Handling

Errors will be handled through simple notifications and log files.

Each application will maintain its own logs.

Errors should include enough technical information to support troubleshooting without creating an elaborate centralized error-management system.

### 7.3 Startup Behavior

PeP-C should support partial startup.

Failure of one feature should not automatically prevent unrelated features from working.

For example:

- A disconnected PC should not prevent access to Settings

- A telemetry failure should not prevent access to Controls

- Missing Wake-on-LAN configuration should not prevent ordinary PC communication

## 8. Development and Testing

### 8.1 Development Approach

Development will follow a vertical-slice approach.

Rather than completing every subsystem independently, development will begin with a small functional version of the entire system.

Additional functionality will be introduced incrementally.

### 8.2 Initial Prototype: Version 0.1

The first prototype will establish the basic communication architecture.

- Raspberry Pi

- Pygame interface

- Dark theme and basic panels

- TCP client

- JSON message handling

- Connection status display

- CPU usage display

- Automatic reconnection

- Touchscreen interaction

- Windows

- Python companion application

- TCP server

- CPU telemetry collection

- JSON responses

- Basic logging

### 8.3 Prototype Completion Criteria

Prototype 0.1 will be considered complete when:

1. The Raspberry Pi can launch the PeP-C interface

2. The Windows companion can start and listen for connections

3. Both devices can communicate over Wi-Fi

4. The handheld displays an accurate connection status

5. The handheld can request CPU usage

6. Windows returns CPU usage in a JSON response

7. The handheld successfully displays the returned value

8. The handheld detects connection loss and attempts reconnection

### 8.4 Testing

Basic automated tests will be written for important functions.

Initial testing areas include:

- TCP communication

- JSON message handling

- Configuration loading

- Telemetry parsing

- Remote command processing

- Connection recovery

Hardware-specific functionality will also receive manual testing.

## 9. Explicitly Excluded From Initial Scope

The following features are not included in the initial v1 implementation:

- USB communication

- Windows desktop streaming

- Remote monitor switching

- Plugin or third-party application frameworks

- Multiple user accounts

- Elaborate error-management infrastructure

- Extensive customizable input mappings

- Comprehensive automated system testing

These features may be reconsidered in future versions if they become genuinely useful.

## 10. Development Principles

All development should follow these principles:

- Keep the project small and achievable

- Avoid implementing features before they are needed

- Prefer simple solutions over unnecessary abstractions

- Maintain separation between the Raspberry Pi and Windows responsibilities

- Test functionality before expanding the project

- Keep documentation consistent with actual implementation

- Preserve the ability to replace individual components when necessary

- Do not sacrifice working functionality for premature optimization

**Primary objective:** Build a reliable, functional handheld PC companion with a limited and clearly defined feature set.