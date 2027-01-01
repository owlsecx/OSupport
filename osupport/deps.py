

#!/usr/bin/env python3
import argparse
try:
    import tkinter as tk
    from tkinter import ttk, scrolledtext, messagebox, filedialog
except ImportError:
    tk = None
    ttk = None
    scrolledtext = None
    messagebox = None
    filedialog = None
import platform
import psutil
import requests
import os
import sys
import socket
from datetime import datetime
