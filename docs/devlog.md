# Dev Log!

## 11/28/26

- Created Project filesystem and finished writing the project specifications
- Created project goals in `development-roadmap.md`
- Created connection specifications in `communications.md`
- Established seperate startup processes for PC and Handheld
- Implemented JSON config loading and auto default generation
- Added checks for config structure, app name, and logging level
- Created terminal and file logging, with logs appended between launches
- Invalid JSON and invalid logging levels stop initialization and generate error logs
- Tested normal startup on both Windows and Pi
- Successful default config regeneration, invalid JSON handling, and invalid logging-level handling
- Verified startup and generation of config and log files on Pi

## 11/30/26

- Implemented a TCP server and client
- Successful ping/pong communication between the PC and the Pi
- Added newline-delimited message buffering and processing (including support for fragmented and consecutive messages)
- Enforced 64KB max message size with room for later configuration
 
### Today's Tests:
- Normal ping/pong communication
- Fragmented message
- Multiple message
- Incomplete message with disconnect
- Oversized message
- Verified that the server continues accepting connections after client disconnections

### Next Steps:
- Add background server execution via non-daemon thread
- Add controlled server shutdown and socket cleanup
- Integrate server into PC companion application