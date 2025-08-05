import json
import os

# Load the JSON data from the file
with open('host2_correlated.json') as f:
    correlated_events_dict = json.load(f)

# for i in correlated_events_dict:
#     print(i)
#print(correlated_events_dict["{852a2b86-6aa0-6543-720d-000000000a00}"])
#print(correlated_events_dict["{852a2b86-fdeb-652d-9301-000000000a00}"])
    #print(correlated_events_dict[i])
#suspicious_log_DB = {}
# query = [[] for _ in range(len(path))]

# for index,(key, value) in enumerate(path.items()):
#     #print(index, key, value)
#     for i in range(len(value)):
#         if value[i][1] is not None:
#             query[index].append(value[i])
# #print(query)  
#print(query)

system_field =['Provider Name','Provider Guid', 'EventID', 'Version', 'Level', 'Task', 'Opcode', 'Keywords', 'TimeCreated', 'EventRecordID', 'Correlation', 'Execution ProcessID','Execution ThreadID', 'Channel', 'Computer', 'Security UserID']#, 'Security UserID'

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
}

file_list = []
def query_guid(correlated_events_dict, query_guid_list):
    for query_guid in query_guid_list:
        print(correlated_events_dict[query_guid])
        if query_guid in correlated_events_dict:
            #print(f"\nCorrelated Events for GUID {query_guid}:")
            #suspicious_log_DB[query_guid]= correlated_events_dict[query_guid]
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
                print(f"\nEvent:",event_id_dict[int(event['event_ID'])]['EventName'])
                print("EventID:", event['event_ID'])
                #print("ProcessID:", event['Execution ProcessID'])
                print("Image:", event['Image'])
                # if 'ImageLoaded' in event:
                #     print("ImageLoaded:", event['ImageLoaded'])
                if 'TargetFilename' in event:
                    print("TargetFilename:", event['TargetFilename'])
                    file_list.append([event['TargetFilename'],event['TimeCreated'],query_guid])
                # if 'LogonGuid' in event:
                #     print("LogonGuid:", event['LogonGuid'])
                # if 'ParentImage' in event:
                #     print("ParentImage:", event['ParentImage'])
                # if 'ParentProcessGuid' in event:
                #     print("ParentProcessGuid:", event['ParentProcessGuid'])
                if 'activity_id' in event:
                    print("activity_id:", event['activity_id'])
                if 'EventType' in event:
                    print("EventType:", event['EventType'])
                if 'CommandLine' in event:
                    print("CommandLine:", event['CommandLine'])
                if 'PipeName' in event:
                    print("PipeName:", event['PipeName'])
                if 'ImageLoaded' in event:
                    print("ImageLoaded:", event['ImageLoaded'])
                # if 'LogonGuid' in event:
                #     print("LogonGuid:", event['LogonGuid'])
                # if 'TimeCreated' in event:
                #     print("TimeCreated:", event['TimeCreated'])
                # if 'CommandLine' in event:
                #     print("CommandLine:", event['CommandLine'])


                
        else:
            print(f"No correlated events found for GUID {query_guid}.")
# def query_event_id(correlated_events_dict, query_event_id):
#     found_events = []
#     for guid, events in correlated_events_dict.items():
#         for event in events:
#             if event['event_ID'] == query_event_id:
#                 found_events.append((guid, event))

#     if found_events:
#         #print(f"\nCorrelated Events for EventID {query_event_id}:")
#         for guid, event in found_events:
#             print(f"\nGUID: {guid}")
#             # print("EventID:", event['EventID'])
#             # print("Level:", event['Level'])
#             # print("Task:", event['Task'])
#             # print("Opcode:", event['Opcode'])
#             # print("Channel:", event['Channel'])
#             # print("TimeCreated:", event['TimeCreated'])
#             # print("ProcessID:", event['ProcessID'])
#             # print("Image:", event['Image'])
#             # if 'ImageLoaded' in event:
#             #         print("ImageLoaded:", event['ImageLoaded'])
#             # if 'TargetFilename' in event:
#             #     print("TargetFilename:", event['TargetFilename'])
#             # if 'ParentImage' in event:
#             #     print("ParentImage:", event['ParentImage'])
#             # if 'EventType' in event:
#             #     print("EventType:", event['EventType'])
#             # if 'PipeName' in event:
#             #     print("PipeName:", event['PipeName'])
#             event_id = int(event['event_ID'])
#             print(f"\nEvent",event_id, ": ",event['EventName'])
#             print()
#             for field in system_field:
#                 print(field,': ', event[field])
                

#             for EventData in event_id_dict[event_id]['EventData']:
#                 print(EventData,': ', event[EventData])
                    
#     else:
#         print(f"No correlated events found for EventID {query_event_id}.")

#     # EventName to EvenID mapping
# def print_event_id(event_name):
#     for event_id, event_info in event_id_dict.items():
#         if event_info['EventName'] == event_name:
#             print(f"EventName: {event_name}, EventID: {event_id}")
#             return str(event_id)
#     else:
#         return event_name
# print("====================================================================")
# attack_sequence = {}
# #id_to_guid = {}
# #for attack_path in query:
# for index,(key, attack_path) in enumerate(path.items()):
#     print("Attack Path:")
#     for i in attack_path:
#         print(i[0])
#     print()
#     technique = []
#     tactic = []
#     for i in attack_path:
#         if len(i[-2]) >0:
#             for t in i[-2]:
#                 if t not in tactic:
#                     tactic.append(t)
#             #print("     ",i[-2])
#         if len(i[-1]) >0:
#             for t in i[-1]:
#                 if t not in technique:
#                     technique.append(t)
#     print("technqiue:",technique)
#     print("tactic:",tactic)
#             #print("     ",i[-1])
#     #print("Query: ",attack_path)
#     #for query_list in attack_path:
#     if len(attack_path)> 0:
#         for query_string in attack_path:
#             print()
#             print("..........")
#             print("Keyword :",query_string[1])
#         # matching_guids = [guid for guid, events in correlated_events_dict.items() if any(
#         #                                                                                     event_item is not None and query_string.lower() in str(event_item).lower()
#         #                                                                                     for event in events 
#         #                                                                                     for event_item in event.values()
#         #                                                                                 )
#         #                 ]

#         # print(f"\nGUIDs where '{query_string}' is present: {matching_guids}")
#             query_guid(correlated_events_dict, [query_string[1]])
#     print()

# print("supspicious_log_DB",suspicious_log_DB)
# print("file_list:",file_list)

# with open("DB/DC_suspicious.json", 'w') as json_file:
#     json.dump(suspicious_log_DB, json_file)

# with open("DB/DC_suspicious_file.json", 'w') as json_file:
#     json.dump(file_list, json_file)
query_string = input("Enter guid:")
#print(query_string)
query_guid(correlated_events_dict, [query_string])