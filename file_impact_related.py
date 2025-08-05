import json
import os

# with open('host1_correlated.json') as f:
#     correlated_events_dict = json.load(f)
# with open("DB/host1_suspicious.json") as f:
#     suspicious_log_DB = json.load(f)

# with open("DB/host1_suspicious_file.json") as f:
#     file_list = json.load(f)

# with open("image_process_name_host1.json") as f:
#     image_process_name = json.load(f)
# with open("DB/host1_id.json") as f:
#     id_to_guid = json.load(f)
with open('host1_correlated.json') as f:
    correlated_events_dict = json.load(f)
#filename = 'lockbit_host2.json'#'logdumper-main/lockbit_host2.json'
# with open(filename, 'r') as json_file:
#     suspicious_log_DB = json.load(json_file)
#print(file_list)
event_id_dict = {
    1: {'EventID': 1, 'EventName': 'ProcessCreate', 'Description': 'Process Create', 'EventData': ['UtcTime', 'ProcessGuid', 'ProcessId', 'Image', 'CommandLine', 'CurrentDirectory', 'User', 'LogonGuid', 'LogonId', 'TerminalSessionId', 'IntegrityLevel', 'Hashes', 'ParentProcessGuid', 'ParentProcessId', 'ParentImage', 'ParentCommandLine']},
    2: {'EventID': 2, 'EventName': 'FileCreateTime', 'Description': 'File creation time', 'EventData': ['UtcTime', 'ProcessGuid', 'ProcessId', 'Image', 'TargetFilename', 'CreationUtcTime', 'PreviousCreationUtcTime']},
    3: {'EventID': 3, 'EventName': 'NetworkConnect', 'Description': 'Network connection detected', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','User','Protocol','Initiated','SourceIsIpv6','SourceIp','SourceHostname','SourcePort','SourcePortName','DestinationIsIpv6','DestinationIp','DestinationHostname','DestinationPort','DestinationPortName']},
    4: {'EventID': 4, 'EventName': 'n/a', 'Description': 'Sysmon service state change (cannot be filtered)', 'EventData': ['UtcTime','State','Version','SchemaVersion']},
    5: {'EventID': 5, 'EventName': 'ProcessTerminate', 'Description': 'Process terminated', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image']},
    6: {'EventID': 6, 'EventName': 'DriverLoad', 'Description': 'Driver Loaded', 'EventData': ['UtcTime','ImageLoaded','Hashes','Signed','Signature','SignatureStatus']},
    7: {'EventID': 7, 'EventName': 'ImageLoad', 'Description': 'Image loaded', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','ImageLoaded','Hashes','Signed','Signature','SignatureStatus']},
    8: {'EventID': 8, 'EventName': 'CreateRemoteThread', 'Description': 'CreateRemoteThread detected', 'EventData': ['UtcTime','SourceProcessGuid','SourceProcessId','SourceImage','TargetProcessGuid','TargetProcessId','TargetImage','NewThreadId','StartAddress','StartModule','StartFunction']},
    9: {'EventID': 9, 'EventName': 'RawAccessRead', 'Description': 'RawAccessRead detected', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','Device']},
    10: {'EventID': 10, 'EventName': 'ProcessAccess', 'Description': 'Process accessed', 'EventData': ['UtcTime','SourceProcessGuid','SourceProcessId','SourceImage','TargetProcessGuid','TargetProcessId','TargetImage','GrantedAccess','CallTrace']},
    11: {'EventID': 11, 'EventName': 'FileCreate', 'Description': 'File created', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','TargetFilename','CreationUtcTime']},
    12: {'EventID': 12, 'EventName': 'RegistryEvent', 'Description': 'Registry object added or deleted', 'EventData': ['EventType','UtcTime','ProcessGuid','ProcessId','Image','TargetObject']},
    13: {'EventID': 13, 'EventName': 'RegistryEvent', 'Description': 'Registry value set', 'EventData': ['EventType','UtcTime','ProcessGuid','ProcessId','Image','TargetObject','Details']},
    14: {'EventID': 14, 'EventName': 'RegistryEvent', 'Description': 'Registry object renamed', 'EventData': ['EventType','UtcTime','ProcessGuid','ProcessId','Image','TargetObject','NewName']},
    15: {'EventID': 15, 'EventName': 'FileCreateStreamHash', 'Description': 'File stream created', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','TargetFilename','CreationUtcTime','Hashes']},
    16: {'EventID': 16, 'EventName': 'n/a', 'Description': 'Sysmon configuration change (cannot be filtered)', 'EventData': ['UtcTime','Configuration','ConfigurationFileHash']},
    17: {'EventID': 17, 'EventName': 'PipeEvent', 'Description': 'Named pipe created', 'EventData': ['UtcTime','ProcessGuid','ProcessId','PipeName','Image']},
    18: {'EventID': 18, 'EventName': 'PipeEvent', 'Description': 'Named pipe connected', 'EventData': ['UtcTime', 'ProcessGuid', 'ProcessId', 'PipeName', 'Image']},
    19: {'EventID': 19, 'EventName': 'WmiEvent', 'Description': 'WMI filter', 'EventData': ['EventType','UtcTime','Operation','User','EventNamespace','Name','Query']},
    20: {'EventID': 20, 'EventName': 'WmiEvent', 'Description': 'WMI consumer', 'EventData': ['EventType','UtcTime','Operation','User','Name','Type','Destination']},
    21: {'EventID': 21, 'EventName': 'WmiEvent', 'Description': 'WMI consumer filter', 'EventData': ['EventType','UtcTime','Operation','User','Consumer','Filter']},
    22: {'EventID': 22, 'EventName': 'DNSQuery', 'Description': 'DNS query', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','QueryName','QueryStatus','QueryResults','Image']},
    23: {'EventID': 23, 'EventName': 'FileDelete', 'Description': 'File Delete archived', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','User','Image','TargetFilename','Hashes','IsExecutable','Archived']},
    24: {'EventID': 24, 'EventName': 'ClipboardChange', 'Description': 'New content in the clipboard', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','User','Image','Session','Clientinfo','Hashes','IsExecutable','Archived']},
    25: {'EventID': 25, 'EventName': 'ProcessTampering', 'Description': 'Process image change', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','Type','User']},
    26: {'EventID': 26, 'EventName': 'FileDeleteDetected', 'Description': 'File Delete logged', 'EventData': ['UtcTime','ProcessGuid','ProcessId','User','Image','TargetFilename','Hashes','IsExecutable']},
    27: {'EventID': 27, 'EventName': 'FileBlockExecutable', 'Description': 'File Block Executable', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','User','Image','TargetFilename','Hashes']},
    28: {'EventID': 28, 'EventName': 'FileBlockShredding', 'Description': 'File Block Shredding', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','User','Image','TargetFilename','Hashes',]},
    29: {'EventID': 29, 'EventName': 'FileExecutableDetected', 'Description': 'File Executable Detected', 'EventData': ['RuleName','UtcTime','ProcessGuid','ProcessId','User','Image','TargetFilename','Hashes',]},
    255: {'EventName': 'Error', 'Description': 'Error occurred within Sysmon. Can happen under heavy load, due to bugs, or security/integrity conditions not met.', 'EventData': []},
    5156: {'EventID': 5156, 'EventName': 'Filtering Platform Connection','EventData': ['Application','DestAddress','SourceAddress','DestPort','ProcessID']},#,'Application','DestAddress','SourceAddress','DestPort','ProcessID','IpAddress','RelativeTargetName'
    5145: {'EventID': 5145, 'EventName':'A network share object was checked to see whether client can be granted desired access.','EventData': []},
}
before_after_file ={}
def query_guid(correlated_events_dict, query_guid_list):
    for query_guid in query_guid_list:
        if query_guid in correlated_events_dict:
            print(f"\nEvents for GUID {query_guid}:")
            for index, event in enumerate(correlated_events_dict[query_guid], start=1):
                
                # print all detail log information
                '''
                event_id = int(event['EventID'])
                print(f"\n\nEvent",event_id, ": ",event['EventName'])
                print()
                for filed in system_field:
                    print(filed,': ',event[filed])
                    

                for EventData in event_id_dict[event_id]['EventData']:
                    print(EventData,': ', event[EventData])
                '''
                # print partial log information
                
                #print("EventID:", event['event_ID'])
                #print("ProcessID:", event['Execution ProcessID'])
                if 'Image' in event:
                    print("Image:", event['Image'])
                # if 'ImageLoaded' in event:
                #     print("ImageLoaded:", event['ImageLoaded'])
                print(f"\nEvent:",event_id_dict[int(event['event_ID'])]['EventName'])
                if 'TargetFilename' in event:
                    print("TargetFilename:", event['TargetFilename'])
                # if 'ParentImage' in event:
                #     print("ParentImage:", event['ParentImage'])
                # if 'ParentProcessGuid' in event:
                #     print("ParentProcessGuid:", event['ParentProcessGuid'])
                if 'EventType' in event:
                    print("EventType:", event['EventType'])
                if 'CommandLine' in event:
                    print("CommandLine:", event['CommandLine'])
                if 'PipeName' in event:
                    print("PipeName:", event['PipeName'])
                # if 'TimeCreated' in event:
                #     print("TimeCreated:", event['TimeCreated'])
                #     if event['TimeCreated'] >= time:
                #         print("after")
                #         if query_guid not in before_after_file[query_string]["after"]:
                #             before_after_file[query_string]["after"].append(query_guid)
                #     else:
                #         print("before")
                #         if query_guid not in before_after_file[query_string]["before"]:
                #             before_after_file[query_string]["before"].append(query_guid)



                
        else:
            print(f"No correlated events found for GUID {query_guid}.")


    
query_string = input("Query filename:")
# for query in file_list:
#     exclude = query[2]
#     time = query[1]
#     query_string = query[0]#os.path.basename(query[0])
    
#     query_string = print_event_id(query_string)
#print(query_string)
# if query_string.isdigit():
#     query_event_id(correlated_events_dict, query_string)
# else:
matching_guids = [guid for guid, events in correlated_events_dict.items() if any(
                                                                                        event_item is not None and query_string.lower() in str(event_item).lower()
                                                                                        for event in events 
                                                                                        for event_item in event.values()
                                                                                    )
                    ]
    # matching_guids.remove(exclude)
    # print(f"\nGUIDs where '{query_string}' is present:{exclude} \n {matching_guids}")
    # before_after_file[query_string] = {"before":[],"create":exclude,"after":[]}
query_guid(correlated_events_dict, matching_guids)

# print(before_after_file)
# not_include_guid = []
# for key,value in before_after_file.items():
#     print("filename:")
#     print(key)
#     print("before:")
#     if len(value["before"]) == 0:
#         print("None")
#     else:
#         for i in value["before"]:
#             if i in image_process_name and i in id_to_guid:
#                 print(image_process_name[i],i,id_to_guid[i])
#             elif i in image_process_name and i not in id_to_guid:
#                 not_include_guid.append(i)
#                 print(image_process_name[i],i)
#             elif i in id_to_guid:
#                 print(i,id_to_guid[i])
#             else:
#                 print("Unknown",i)
#                 not_include_guid.append(i)
#     print("create:")
#     if value["create"] in image_process_name:
#         print(image_process_name[value["create"]],value["create"],id_to_guid[value["create"]])
#     elif value["create"] in image_process_name and value["create"] not in id_to_guid:
#         print(image_process_name[value["create"]],value["create"])
#         not_include_guid.append(i)
#     elif value["create"] in id_to_guid:
#         print(value["create"],id_to_guid[value["create"]])
#     else:
#         print("Unknown",value["create"])
#         not_include_guid.append(i)
#     print("after:")
#     for i in value["after"]:
#         if i in image_process_name and i in id_to_guid:
#             print(image_process_name[i],i,id_to_guid[i])
#         elif i in image_process_name and i not in id_to_guid:
#             print(image_process_name[i],i)
#             not_include_guid.append(i)
#         elif i in id_to_guid:
#             print(i,id_to_guid[i])
#         else:
#             print("Unknown",i)
#             not_include_guid.append(i)
#     print()


# with open("DB/host1_not_include.json", 'w') as json_file:
#     json.dump(not_include_guid, json_file)