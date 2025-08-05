 # Load dictionary from JSON file in another project
import json
import os
from datetime import datetime
from collections import defaultdict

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
    5156: {'EventID': 5156, 'EventName': 'Filtering Platform Connection','EventData': ['Application','DestAddress','SourceAddress','DestPort','ProcessID']},#,'Application','DestAddress','SourceAddress','DestPort','ProcessID','IpAddress','RelativeTargetName'
}
processid_dic = {}
def parse_sysmon_log(json_logs):
    events = {}
    guid = []

    #event_data_11 = ['User', 'Image', 'ProcessGuid', 'CreationUtcTime', 'UtcTime','TargetFilename','ProcessId','RuleName']
    #event_data_other = [ 'Image', 'ProcessGuid', 'CreationUtcTime', 'UtcTime','CommandLine','ParentProcessGuid','ParentCommandLine']
    for event_elem in json_logs:
        event_data = {}
        #print(event_elem)
        #event_data['TimeCreated'] = 0
        event_data['event_ID'] = event_elem['_source']['winlog']['event_id']
        event_data_fields =  ['User', 'Image', 'ProcessGuid', 'CreationUtcTime', 'UtcTime','TargetFilename','ProcessId','RuleName']#event_id_dict[int(event_data['event_ID'])]['EventData']
        if int(event_data['event_ID']) == 11:
            event_data['EventName'] = "File Create"
            event_data['TimeCreated'] = event_elem['_source']['@timestamp']
            #timestamp_str = event_data['TimeCreated'].split('.')[0] + 'Z'
            #event_data['TimeCreated'] = datetime.strptime(timestamp_str,"%Y-%m-%dT%H:%M:%S%z" )
            if 'event_data' in event_elem['_source']['winlog']:
                if event_elem['_source']['winlog']['event_data']:
                    for i in event_data_fields:
                        if i in event_elem['_source']['winlog']['event_data']:
                            event_data[i] = event_elem['_source']['winlog']['event_data'][i]

            # if 'CreationUtcTime' in event_data:
            #     #timestamp_str = event_data['CreationUtcTime'].split('.')[0] + 'Z'
            #     event_data['CreationUtcTime'] = datetime.strptime(event_data['CreationUtcTime'],"%Y-%m-%d %H:%M:%S.%f" )



        # if 'CommandLine' in event_elem['_source']['winlog']:
        #     event_data['EventName'] = event_id_dict[int(event_data['event_ID'])]['EventName']
        #     event_data['TimeCreated'] = event_elem['_source']['@timestamp']
        #     #timestamp_str = event_data['TimeCreated'].split('.')[0] + 'Z'
        #     #event_data['TimeCreated'] = datetime.strptime(timestamp_str,"%Y-%m-%dT%H:%M:%S%z" )
        #     if 'event_data' in event_elem['_source']['winlog']:
        #         if event_elem['_source']['winlog']['event_data']:
        #             for i in event_data_fields:
        #                 if i in event_elem['_source']['winlog']['event_data']:
        #                     event_data[i] = event_elem['_source']['winlog']['event_data'][i]
        #     # if 'UtcTime' in event_data:


        # if 'ProcessGuid' in event_data:
        #     guid.append(event_data['ProcessGuid'])


        # Convert timestamp to datetime for better handling
        if 'TargetFilename' in event_data:
            if event_data['TargetFilename'] not in events:
                events[event_data['TargetFilename']] = [event_data]
            else:
                events[event_data['TargetFilename']].append(event_data)
    
        # if event_data['TargetFilename'] != 0:
        #     timestamp_str = event_data['TimeCreated'].split('.')[0] + 'Z'
        #     timestamp = datetime.strptime(timestamp_str,"%Y-%m-%dT%H:%M:%S%z" )   #"%Y-%m-%d %H:%M:%SZ"
        #     if 'ProcessGuid' in event_data:
        #         timestamp_key = (event_data['ProcessGuid'], timestamp)
        #     elif 'SourceProcessGUID' in event_data:#event id 10
        #         timestamp_key = (event_data['SourceProcessGUID'], timestamp)
        #         #timestamp_key = (event_data['TargetProcessGUID'], timestamp)      
        #     else:#evnt id 8
        #         timestamp_key = (event_data['event_ID'], timestamp)       

        #     if timestamp_key not in events:
        #         events[timestamp_key] = []

        #     events[timestamp_key].append(event_data)
    #print("processid_dic",processid_dic)    
    return events
filename = 'lockbit_host1.json'#'logdumper-main/lockbit_host2.json'
with open(filename, 'r') as json_file:
    log_list = json.load(json_file)
    
# for title, content in data_dictionary.items():
#     if 'log' in content:
#         print(f"Content of {title}:")
#         #guid = []
file_events = parse_sysmon_log(log_list)

for file,file_event in file_events.items():
    if len(file_event) > 1:
        #print(file_event)
        sorted_event_list = sorted(file_event, key=lambda x: datetime.strptime(x['CreationUtcTime'], '%Y-%m-%d %H:%M:%S.%f'))#, reverse=True
        file_events[file] = sorted_event_list


query_string = input("Query filename:")
def find_and_print_values(dictionary, string):
    found = False
    for key, value in dictionary.items():
        if string in key:
            print(f"Create File {key}:")
            for item in value:
                print('   - User:',item['User'])
                print('   - Image:',item['Image'],' ProcessGuid:',item['ProcessGuid'])
                print('   - CreationUtcTime:',item['CreationUtcTime'])
                print()

            found = True
    if not found:
        print(f"no file result realted to '{string}'")

# 使用函数进行检查并打印结果
find_and_print_values(file_events, query_string)

# # print("=============================================")
# # query_list = ["{852a2b86-3cc4-6543-ea04-000000000a00}","{852a2b86-3ccb-6543-0c05-000000000a00}","{852a2b86-3cca-6543-0b05-000000000a00}","{852a2b86-3cc9-6543-f004-000000000a00}","{852a2b86-3cc9-6543-ef04-000000000a00}","{852a2b86-3cc9-6543-ee04-000000000a00}","{852a2b86-3cbd-6543-da04-000000000a00}","{852a2b86-3cbc-6543-d904-000000000a00}","{852a2b86-fdeb-652d-9301-000000000a00}"]
# # for query_string in query_list:
# #     print("Query Keyword :",query_string)
# #     # matching_guids = [guid for guid, events in correlated_events_dict.items() if any(
# #     #                                                                                     event_item is not None and query_string.lower() in str(event_item).lower()
# #     #                                                                                     for event in events 
# #     #                                                                                     for event_item in event.values()
# #     #                                                                                 )
# #     #                 ]

# #     # print(f"\nGUIDs where '{query_string}' is present: {matching_guids}")
# #     query_guid(correlated_events_dict, [query_string])

# # print(len(log_list))