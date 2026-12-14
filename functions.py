import os
import datetime
import json
import config as cfg




# print_header(text)
def print_header(text):

    if cfg.headers_all_caps:
        header_text = text.upper().strip()
    else:
        header_text = text.lower().strip()
    width = len(header_text) + 8
    border = "#" * width

    print(border)
    print(f"##  {header_text}  ##")
    print(border)


# space([i | optional])
def space(i=1):
    for _ in range(i):
        print("")

# timestamp()
def timestamp():
    timestamp = datetime.datetime.now().strftime(
        "%H:%M:%S %Y-%m-%d" if cfg.swedish_timestamp
        else "%m/%d/%Y %I:%M:%S %p"
    )
    return timestamp