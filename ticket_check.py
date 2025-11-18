#!/usr/bin/env python3

import csv
import re
import operator

error_dict = {}
user_dict = {}

def error_sifter(msg_type, msg):
        if msg_type == "ERROR":
                if msg not in error_dict:
                        error_dict[msg] = 0
                error_dict[msg] += 1

def user_msg_counter(msg_type, user):
        if user not in user_dict:
                user_dict[user] = {"INFO": 0, "ERROR": 0}
        user_dict[user][msg_type] += 1

def main():
        with open ("syslog.log", "r") as f:
                pattern = r"ticket: ([A-Z]+) (.+?)(?:\[#\d+\])? \((.*)\)"
                for line in f:
                        msg_type, msg, user = re.search(pattern, line).groups()
                        error_sifter(msg_type, msg)
                        user_msg_counter(msg_type, user)
                
                with open("error_message.csv", "w") as error_csv:
                        header_error = ["Error", "Count"]
                        writer = csv.DictWriter(error_csv, fieldnames= header_error)
                        writer.writeheader()
                        
                        desc_error = sorted(error_dict.items(), key=operator.itemgetter(1), reverse=True)
                        for error_msg, error_count in desc_error:
                                writer.writerow({"Error": error_msg, "Count": error_count})

                with open("user_statistics.csv", "w") as user_csv:
                        header_user = ["Username", "INFO", "ERROR"]
                        writer = csv.DictWriter(user_csv, fieldnames= header_user)
                        writer.writeheader()

                        user_stat = sorted(user_dict.items())
                        for person, stats in user_stat:
                                writer.writerow({"Username": person, "INFO": stats["INFO"], "ERROR": stats["ERROR"]})
        
main()
