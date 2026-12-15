#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    for param in sys.argv[1:]:
        if param.find("ism") != len(param) - 3:
            print(param + "ism")
