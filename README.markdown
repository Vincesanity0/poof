# Caller ID Spoofer App

This is a Python-based caller ID spoofing application built for educational purposes as part of a school project. It interfaces with an Asterisk server via the Asterisk Manager Interface (AMI) to initiate calls with a custom caller ID. The app is designed to be simple and user-friendly, intended for ethical security testing (e.g., penetration testing simulations) in a controlled environment.

**WARNING**: Caller ID spoofing can be illegal if used for malicious purposes (e.g., fraud, harassment). Always obtain explicit permission, comply with local laws, and use this tool responsibly in ethical testing scenarios. The author is not responsible for any misuse.

## Features
- Simple Tkinter GUI with input fields for AMI credentials, extension, spoofed caller ID, and destination number.
- Connects to an Asterisk server to originate calls with a custom caller ID.
- Basic input validation for phone numbers.
- Error handling for connection and call failures.

## Prerequisites
- **Asterisk Server**: Install FreePBX (e.g., on AWS) with a SIP trunk and extension configured.
- **SIP Provider**: Use a provider that supports custom caller IDs (e.g., Flowroute, Twilio).
- **Softphone**: Install Linphone or Zoiper to answer calls initiated by the app.
- **Python 3**: No external dependencies beyond standard libraries (socket, tkinter).
- **AMI Enabled**: Configure Asterisk’s Manager Interface (see below).

## Setup Instructions
1. **Set Up Asterisk/FreePBX**:
   - Install FreePBX on a VM with an external IP or port forwarding (SIP: TCP/UDP 5060, RTP: UDP 10000-20000).
   - Configure SIP settings: external address, local networks, codecs (ulaw, alaw, gsm, g726).
   - Set up a SIP trunk with your provider and a SIP extension (e.g., `1000`).
   - Enable AMI in `/etc/asterisk/manager.conf`:
     ```ini
     [general]
     enabled = yes
     port = 5038
     bindaddr = 0.0.0.0

     [amiuser]
     secret = yourstrongpassword
     deny = 0.0.0.0/0.0.0.0
     permit = 127.0.0.1/255.255.255.0
     read = system,call,log,verbose,command,agent,user,config,dtmf,reporting,cdr,dialplan,originate
     write = system,call,log,verbose,command,agent,user,config,dtmf,reporting,cdr,dialplan,originate
     ```
   - Reload AMI: `asterisk -rx "manager reload"`.

2. **Configure Softphone**:
   - Install Linphone (https://www.linphone.org).
   - Set up with your Asterisk extension, password, and server IP.

3. **Run the App**:
   - Save the script as `spoofer_app.py`.
   - Run: `python spoofer_app.py`.
   - Enter AMI host, port, credentials, your extension, spoofed caller ID, and destination number.
   - Click "Make Call". Answer the call on your softphone to connect to the destination.

## Usage
- **AMI Host/Port**: Your Asterisk server’s IP and AMI port (default: `127.0.0.1:5038`).
- **AMI Username/Password**: Credentials from `manager.conf`.
- **Your Extension**: Your SIP extension (e.g., `1000`).
- **Spoofed Caller ID**: The caller ID to display (e.g., `+1234567890`).
- **Destination Number**: The number to call (e.g., `+1987654321`).
- When you click "Make Call", the app initiates a call to your extension. Answer it on your softphone, and it will connect to the destination with the spoofed caller ID.

## Notes
- Ensure your SIP provider allows custom caller IDs.
- Test manually in FreePBX to confirm setup before using the app.
- If using `chan_pjsip`, update `Channel` in the code to `PJSIP/{extension}`.

## License
MIT License. See `LICENSE` file.

## Disclaimer
This project is for educational purposes only. Do not use for illegal activities. Always comply with local laws and obtain permission for testing.

## Credits
Inspired by Rapid7’s blog post: "How to Build Your Own Caller ID Spoofer: Part 1" (https://www.rapid7.com/blog/post/2018/05/24/how-to-build-your-own-caller-id-spoofer-part-1/).