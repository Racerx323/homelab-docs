#!/usr/bin/python3 -I
"""Supply the Code Registry API key header to the local Codex HTTP transport."""
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


def headers():
    home = Path.home()
    result = subprocess.run(
        ['/usr/bin/doppler', 'secrets', 'get', 'THE_CODE_REGISTRY_MCP_TOKEN',
         '--project', 'homelab-dev', '--config', 'dev_personal', '--plain',
         '--no-read-env', '--no-check-version', '--silent'],
        cwd=home, env={'HOME': str(home), 'PATH': '/usr/bin:/bin'},
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        timeout=12, check=True)
    token = result.stdout.removesuffix(b'\n')
    if not re.fullmatch(rb'[A-Za-z0-9._~+/-]{16,8192}=*', token):
        raise ValueError('invalid API key')
    return {'X-API-Key': token.decode('ascii')}


def main():
    if len(sys.argv) != 1 or not stat.S_ISFIFO(os.fstat(1).st_mode):
        return 1
    try:
        print(json.dumps(headers()), flush=True)
    except (OSError, ValueError, subprocess.SubprocessError):
        print('Code Registry credential unavailable', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
