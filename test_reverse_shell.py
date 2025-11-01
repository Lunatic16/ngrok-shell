#!/usr/bin/env python3
"""
Test script to verify ngrok reverse shell functionality
This script simulates a target that connects back to the ngrok tunnel
"""

import socket
import subprocess
import sys
import time


def test_reverse_shell_connection(host, port):
    """
    Test the reverse shell connection by connecting to the specified host and port
    """
    try:
        # Create a socket connection
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.connect((host, port))
        
        print(f"Successfully connected to {host}:{port}")
        
        # Send a test command
        test_socket.send(b"echo 'Test connection successful'\n")
        
        # Receive response
        response = test_socket.recv(1024).decode('utf-8')
        print(f"Response from listener: {response}")
        
        # Close connection
        test_socket.close()
        
        return True
    except Exception as e:
        print(f"Error connecting to {host}:{port} - {e}")
        return False


def main():
    if len(sys.argv) != 3:
        print("Usage: python test_reverse_shell.py <host> <port>")
        print("Example: python test_reverse_shell.py localhost 4444")
        sys.exit(1)
    
    host = sys.argv[1]
    try:
        port = int(sys.argv[2])
    except ValueError:
        print("Port must be a number")
        sys.exit(1)
    
    print(f"Testing reverse shell connection to {host}:{port}")
    success = test_reverse_shell_connection(host, port)
    
    if success:
        print("Test completed successfully")
    else:
        print("Test failed")


if __name__ == "__main__":
    main()