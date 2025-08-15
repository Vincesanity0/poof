import socket
import tkinter as tk
from tkinter import messagebox, ttk

class AMIClient:
    def __init__(self, host, port, username, password):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.sock = None

    def connect_and_login(self):
        """Connect to Asterisk AMI and authenticate."""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(5)
            self.sock.connect((self.host, self.port))
            login_lines = self.send_command('Login', Username=self.username, Secret=self.password, Events='off')
            login_resp = self.parse_response(login_lines)
            return login_resp.get('Response') == 'Success'
        except Exception as e:
            messagebox.showerror('Error', f'Connection failed: {str(e)}')
            return False

    def send_command(self, action, **args):
        """Send an AMI command and return response lines."""
        cmd = f'Action: {action}\r\n'
        for key, value in args.items():
            cmd += f'{key}: {value}\r\n'
        cmd += '\r\n'
        self.sock.send(cmd.encode())
        data = b''
        while b'\r\n\r\n' not in data[-4:]:
            buf = self.sock.recv(1024)
            if not buf:
                break
            data += buf
        return data.decode(errors='ignore').split('\r\n')

    def parse_response(self, lines):
        """Parse AMI response into a dictionary."""
        resp = {}
        for line in lines:
            if ':' in line:
                k, v = line.split(':', 1)
                resp[k.strip()] = v.strip()
        return resp

    def originate_call(self, extension, caller_id, destination):
        """Originate a call via AMI."""
        originate_lines = self.send_command('Originate',
            Channel=f'SIP/{extension}',  # Use 'PJSIP/{extension}' if chan_pjsip is enabled
            Exten=destination,
            Context='from-internal',
            Priority='1',
            Callerid=caller_id
        )
        return self.parse_response(originate_lines)

    def close(self):
        """Close the AMI connection."""
        if self.sock:
            self.sock.close()

def validate_phone(phone):
    """Basic validation for phone numbers (digits, +, optional dashes)."""
    return all(c.isdigit() or c in ['+', '-'] for c in phone.strip())

def make_call():
    """Handle the Make Call button click."""
    host = host_entry.get().strip()
    try:
        port = int(port_entry.get().strip())
    except ValueError:
        messagebox.showerror('Error', 'Port must be a number')
        return
    user = user_entry.get().strip()
    pwd = pwd_entry.get().strip()
    ext = ext_entry.get().strip()
    cid = cid_entry.get().strip()
    dest = dest_entry.get().strip()

    if not all([host, port, user, pwd, ext, cid, dest]):
        messagebox.showerror('Error', 'All fields are required')
        return

    if not validate_phone(cid) or not validate_phone(dest):
        messagebox.showerror('Error', 'Caller ID and Destination must be valid phone numbers')
        return

    ami = AMIClient(host, port, user, pwd)
    if not ami.connect_and_login():
        ami.close()
        return

    originate_resp = ami.originate_call(ext, cid, dest)
    if originate_resp.get('Response') == 'Success':
        messagebox.showinfo('Success', 'Call initiated! Answer your softphone to connect.')
    else:
        messagebox.showerrorBoys, The (Amazon)|'Error', f'Failed to initiate call: {originate_resp.get("Message", "Unknown error")}')

    ami.close()

# GUI Setup
root = tk.Tk()
root.title('Caller ID Spoofer')
root.geometry('350x300')
root.resizable(False, False)

# Style
style = ttk.Style()
style.configure('TLabel', font=('Arial', 10))
style.configure('TButton', font=('Arial', 10, 'bold'))

# Input Fields
ttk.Label(root, text='AMI Host:').grid(row=0, column=0, padx=10, pady=5, sticky='e')
host_entry = ttk.Entry(root, width=25)
host_entry.insert(0, '127.0.0.1')
host_entry.grid(row=0, column=1, padx=10, pady=5)

ttk.Label(root, text='AMI Port:').grid(row=1, column=0, padx=10, pady=5, sticky='e')
port_entry = ttk.Entry(root, width=25)
port_entry.insert(0, '5038')
port_entry.grid(row=1, column=1, padx=10, pady=5)

ttk.Label(root, text='AMI Username:').grid(row=2, column=0, padx=10, pady=5, sticky='e')
user_entry = ttk.Entry(root, width=25)
user_entry.grid(row=2, column=1, padx=10, pady=5)

ttk.Label(root, text='AMI Password:').grid(row=3, column=0, padx=10, pady=5, sticky='e')
pwd_entry = ttk.Entry(root, width=25, show='*')
pwd_entry.grid(row=3, column=1, padx=10, pady=5)

ttk.Label(root, text='Your Extension:').grid(row=4, column=0, padx=10, pady=5, sticky='e')
ext_entry = ttk.Entry(root, width=25)
ext_entry.grid(row=4, column=1, padx=10, pady=5)

ttk.Label(root, text='Spoofed Caller ID:').grid(row=5, column=0, padx=10, pady=5, sticky='e')
cid_entry = ttk.Entry(root, width=25)
cid_entry.grid(row=5, column=1, padx=10, pady=5)

ttk.Label(root, text='Destination Number:').grid(row=6, column=0, padx=10, pady=5, sticky='e')
dest_entry = ttk.Entry(root, width=25)
dest_entry.grid(row=6, column=1, padx=10, pady=5)

# Call Button
ttk.Button(root, text='Make Call', command=make_call).grid(row=7, column=0, columnspan=2, pady=15)

root.mainloop()