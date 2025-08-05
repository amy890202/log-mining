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
    8: {'EventID': 8, 'EventName': 'CreateRemoteThread', 'Description': 'CreateRemoteThread detected', 'EventData': ['UtcTime','SourceProcessGUID','SourceProcessId','SourceImage','TargetProcessGUID','TargetProcessId','TargetImage','NewThreadId','StartAddress','StartModule','StartFunction']},
    9: {'EventID': 9, 'EventName': 'RawAccessRead', 'Description': 'RawAccessRead detected', 'EventData': ['UtcTime','ProcessGuid','ProcessId','Image','Device']},
    10: {'EventID': 10, 'EventName': 'ProcessAccess', 'Description': 'Process accessed', 'EventData': ['UtcTime','SourceProcessGUID','SourceProcessId','SourceImage','TargetProcessGUID','TargetProcessId','TargetImage','GrantedAccess','CallTrace']},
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
    #5156: {'EventID': 5156, 'EventName': 'Filtering Platform Connection','EventData': ['Application','DestAddress','SourceAddress','DestPort','ProcessID']},#,'Application','DestAddress','SourceAddress','DestPort','ProcessID','IpAddress','RelativeTargetName'
}
beside_sysmon = []
processid_dic = {}
processid_list = []
pid_image = {0:"0"}
def parse_sysmon_log(json_logs):
    events = {}
    guid = []

    event_data_fields = ['Image', 'ImageLoaded', 'ProcessGuid', 'ParentImage', 'ParentProcessGuid','CommandLine','Logonguid','ProcessId','ParentProcessId','Application','DestAddress','SourceAddress','DestPort','ProcessID','IpAddress','RelativeTargetName','SourceProcessGUID','SourceProcessId','SourceImage','TargetProcessGUID','TargetProcessId','TargetImage']
    for event_elem in json_logs:
        ProcessGuid = ''
        if 'event_data' in event_elem['_source']['winlog']:
            if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                ProcessGuid = event_elem['_source']['winlog']['event_data']['ProcessGuid']
        elif "tracker" in event_elem['_source']:
            if "process_guid" in event_elem['_source']['tracker']:
                ProcessGuid = event_elem['_source']['tracker']['process_guid']
            elif "root" in event_elem['_source']['tracker']:
                ProcessGuid = event_elem['_source']['tracker']['root']
        if 'process' in event_elem['_source']['winlog']:
            #if event_elem['_source']['winlog']['process']['pid'] != 4:
            ProcessID = event_elem['_source']['winlog']['process']['pid']
            if ProcessID not in processid_list:
                processid_list.append(ProcessID)
            if 'event_data' in event_elem['_source']['winlog']:
                if 'Image' in event_elem['_source']['winlog']['event_data']:
                    ProcessImage = event_elem['_source']['winlog']['event_data']['Image']
                    if ProcessID not in processid_dic:
                        pid_image[ProcessID] = ProcessImage
                    if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                        if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                            processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
                elif 'ProcessName' in event_elem['_source']['winlog']['event_data']:
                    ProcessImage = event_elem['_source']['winlog']['event_data']['ProcessName']
                    if ProcessID not in processid_dic:
                        pid_image[ProcessID] = ProcessImage
                    if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                        if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                            processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
                elif 'Application' in event_elem['_source']['winlog']['event_data']:
                    ProcessImage = event_elem['_source']['winlog']['event_data']['Application']
                    if ProcessID not in processid_dic and ProcessID != 4:
                        pid_image[ProcessID] = ProcessImage
                    if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                        if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                            processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
                else:
                    if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                        if (ProcessID,'unknown') not in processid_dic:
                            processid_dic[(ProcessID,'unknown')] = ProcessGuid
#        if 'ProcessID' in event_elem['_source']['winlog']['event_data']:
#            if ProcessID not in processid_list:
#                processid_list.append(ProcessID)
#            Processs = event_elem['_source']['windows']['process']['id']

        if 'windows' in event_elem['_source']:
            ProcessID = event_elem['_source']['windows']['process']['id']
            if ProcessID not in processid_list:
                processid_list.append(ProcessID)
           
                
            if 'image' in event_elem['_source']['windows']['process']:
                ProcessImage = event_elem['_source']['windows']['process']['image']
                if ProcessID not in processid_dic:
                    pid_image[ProcessID] = ProcessImage     
                if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                    if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                        processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
            elif 'ProcessName' in event_elem['_source']['winlog']['event_data']:
                ProcessImage = event_elem['_source']['winlog']['event_data']['ProcessName']
                if ProcessID not in processid_dic:
                    pid_image[ProcessID] = ProcessImage
                if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                    if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                        processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
            elif 'event_data' in event_elem['_source']['winlog']:
                if'Application' in event_elem['_source']['winlog']['event_data']:
                    ProcessImage = event_elem['_source']['winlog']['event_data']['Application']
                    if ProcessID not in processid_dic and ProcessID != 4:
                        pid_image[ProcessID] = ProcessImage
                    if ProcessGuid != '':
                        if (ProcessID,ProcessImage.split('\\')[-1].lower()) not in processid_dic:
                            processid_dic[(ProcessID,ProcessImage.split('\\')[-1].lower())] = ProcessGuid
            else:
                if 'ProcessGuid' in event_elem['_source']['winlog']['event_data']:
                    if (ProcessID,'unknown') not in processid_dic:
                        processid_dic[(ProcessID,'unknown')] = ProcessGuid
        #print(evnet_data['PID'])

        



        if 'event_data' in event_elem['_source']['winlog']:
            event_data_elem = event_elem['_source']['winlog']['event_data']
            if 'ProcessId' in event_data_elem:
                ProcessID = event_elem['_source']['windows']['process']['id']
                if ProcessID not in processid_list:
                    processid_list.append(ProcessID)
                if 'ParentProcessId' in event_data_elem:
                    ParentProcessID = event_data_elem['ParentProcessId']
                    if ParentProcessID not in processid_list:
                        processid_list.append(ParentProcessID)
                        
            if ('ProcessId' in event_data_elem and 'Image' in event_data_elem) or ('ParentProcessId' in event_data_elem and 'ParentImage' in event_data_elem):#and event_data['event_ID'] == 1
                #print("hhhhhhhhhhhhhhhhhhhhhhhhhhhhhh")
                if 'ProcessId' in event_data_elem and 'Image' in event_data_elem:
                    if (event_data_elem['ProcessId'],event_data_elem['Image'].split('\\')[-1].lower()) not in processid_dic:
                        pid_image[event_data_elem['ProcessId']] = event_data_elem['Image']
                        processid_dic[(event_data_elem['ProcessId'],event_data_elem['Image'].split('\\')[-1].lower())] = event_data_elem['ProcessGuid']
                        #processid_dic[event_data['ProcessId']] = event_data['ProcessGuid']
                else:
                    if (event_data_elem['ParentProcessId'],event_data_elem['ParentImage'].split('\\')[-1].lower()) not in processid_dic:
                        processid_dic[(event_data['ParentProcessId'],event_data_elem['ParentImage'].split('\\')[-1].lower())] = event_data_elem['ParentProcessGuid']
                        #processid_dic[event_data['ParentProcessId']] = event_data['ParentProcessGuid']
            elif ('ProcessId' in event_data_elem and 'ProcessName' in event_data_elem):#and event_data['event_ID'] == 1
                #print("hhhhhhhhhhhhhhhhhhhhhhhhhhhhhh")
                #if 'ProcessId' in event_data_elem and 'ProcessName' in event_data_elem:
                if (event_data_elem['ProcessId'],event_data_elem['ProcessName'].split('\\')[-1].lower()) not in processid_dic:
                    pid_image[event_data_elem['ProcessId']] = event_data_elem['ProcessName']
                    if ProcessGuid != '':
                        processid_dic[(event_data_elem['ProcessId'],event_data_elem['ProcessName'].split('\\')[-1].lower())] = ProcessGuid
                        #processid_dic[event_data['ProcessId']] = event_data['ProcessGuid']  
            elif ('ProcessId' in event_data_elem and 'Application' in event_data_elem):#and event_data['event_ID'] == 1
                #print("hhhhhhhhhhhhhhhhhhhhhhhhhhhhhh")
                #if 'ProcessId' in event_data_elem and 'Application' in event_data_elem:
                if (event_data_elem['ProcessId'],event_data_elem['Application'].split('\\')[-1].lower()) not in processid_dic and ProcessID != 4:
                    pid_image[event_data_elem['ProcessId']] = event_data_elem['Application']
                    if ProcessGuid != '':
                        processid_dic[(event_data_elem['ProcessId'],event_data_elem['Application'].split('\\')[-1].lower())] = ProcessGuid
            elif ('ProcessId' in event_data_elem and 'Image' not in event_data_elem and 'ProcessName' not in event_data_elem) or ('ParentProcessId' in event_data_elem and 'ParentImage' not in event_data_elem):
                if 'ProcessId' in event_data_elem and 'ProcessGuid' in event_data_elem:
                    if (event_data_elem['ProcessId'],'unknown') not in processid_dic:
                        processid_dic[(event_data_elem['ProcessId'],'unknown')] = event_data_elem['ProcessGuid']
                        #processid_dic[event_data['ProcessId']] = event_data['ProcessGuid']
                else:
                    if 'ParentProcesssGuid' in event_data_elem and 'ParentProcessGuid' in event_data_elem:
                        if (event_data_elem['ParentProcessId'],'unknown') not in processid_dic:
                            processid_dic[(event_data_elem['ParentProcessId'],'unknown')] = event_data_elem['ParentProcessGuid']
                        #processid_dic[event_data['ParentProcessId']] = event_data['ParentProcessGuid']

    print(len(processid_dic))
    print(len(processid_list))
    print(len(pid_image))


    for event_elem in json_logs:
        event_data = {}
        #print(event_elem)
        #event_data['TimeCreated'] = 0
        event_data['event_ID'] = event_elem['_source']['winlog']['event_id']
        if 'related_detection' in event_elem['_source']['enrichment']:
            event_data['DetectionID'] = []
            for i in event_elem['_source']['enrichment']['related_detection']:
                event_data['DetectionID'].append(i['id'])
        # else:
        #     event_data['DetectionID'] = ['-']

        if "tracker" in event_elem['_source']:
            if "process_guid" in event_elem['_source']['tracker']:
                event_data['ProcessGuid'] = event_elem['_source']['tracker']['process_guid']
            elif "root" in event_elem['_source']['tracker']:
                event_data['ProcessGuid'] = event_elem['_source']['tracker']['root']



        if int(event_data['event_ID']) in event_id_dict:
            event_data['EventName'] = event_id_dict[int(event_data['event_ID'])]['EventName']
        else:
            event_data['EventName'] = 'Unknown'
            #if int(event_data['event_ID']) not in beside_sysmon:
            #    beside_sysmon.append(event_data['event_ID'])
        event_data['TimeCreated'] = event_elem['_source']['@timestamp']
        if 'event_data' in event_elem['_source']['winlog']:
            if 'TargetFilename' in event_elem['_source']['winlog']['event_data']:
                event_data['TargetFilename'] = event_elem['_source']['winlog']['event_data']['TargetFilename']
                #print("hi")
            if 'activity_id' in event_elem['_source']['winlog']:
                event_data['activity_id'] = event_elem['_source']['winlog']['activity_id']
            if 'LogonGuid' in event_elem['_source']['winlog']['event_data']:
                #print("koopkkkkkkkkkkkkkk")
                event_data['LogonGuid'] = event_elem['_source']['winlog']['event_data']['LogonGuid']
                #print(event_data['LogonGuid'])

        if 'event_data' in event_elem['_source']['winlog']:
            if event_elem['_source']['winlog']['event_data']:
                for i in event_data_fields:
                    if i in event_elem['_source']['winlog']['event_data']:
                        event_data[i] = event_elem['_source']['winlog']['event_data'][i]
        else:
            print(event_data['event_ID'],' No event_data')
        # if 'Image' in event_data:
        #     print(event_data)
        # if ('ProcessId' in event_data and 'Image' in event_data) or ('ParentProcessId' in event_data and 'ParentImage' in event_data):#and event_data['event_ID'] == 1
        #     #print("hhhhhhhhhhhhhhhhhhhhhhhhhhhhhh")
        #     if 'ProcessId' in event_data and 'Image' in event_data:
        #         if (event_data['ProcessId'],event_data['Image'].split('\\')[-1].lower()) not in processid_dic:
        #             processid_dic[(event_data['ProcessId'],event_data['Image'].split('\\')[-1].lower())] = event_data['ProcessGuid']
        #             #processid_dic[event_data['ProcessId']] = event_data['ProcessGuid']
        #     else:
        #         if (event_data['ParentProcessId'],event_data['ParentImage'].split('\\')[-1].lower()) not in processid_dic:
        #             processid_dic[(event_data['ParentProcessId'],event_data['ParentImage'].split('\\')[-1].lower())] = event_data['ParentProcessGuid']
        #             #processid_dic[event_data['ParentProcessId']] = event_data['ParentProcessGuid']
        
        
        if 'ProcessGuid' not in event_data:
            ProcessID = -1
            if 'process' in event_elem['_source']['winlog']:
                ProcessID = event_elem['_source']['winlog']['process']['pid']  
            if 'ProcessId' in event_elem['_source']['winlog']['event_data']:
                ProcessID = event_elem['_source']['winlog']['event_data']['ProcessId']
            if 'windows' in event_elem['_source']:
                ProcessID = event_elem['_source']['windows']['process']['id']
            if ProcessID != -1:
                if ProcessID in pid_image:
                    id_app = (ProcessID,pid_image[ProcessID].split('\\')[-1].lower())
                else:
                    id_app = (ProcessID,'unknown')
                    if ProcessID != 0:#只有0是没有ProcessGuid的
                        print("no image",ProcessID)
                
                if id_app in processid_dic:
                        #print("kkkkkkkkkkk")
                        #print(event_elem['_source']['winlog']['event_data']['ProcessID'])
                        #print(event_elem['_source']['winlog']['event_data']['Application'].split('\\')[-1].lower())    
                        event_data['ProcessGuid'] = processid_dic[id_app]
                else:
                    event_data['ProcessID_app'] = id_app
                    #print("no guid",id_app)
            else:
                if event_data['event_ID'] != 800:#只有800是没有ProcessGuid的
                    print("No ProcessID",event_data['event_ID'])




            # if event_data['event_ID'] == 10:
            #     event_data['event'] = "ProcessAccess"
            #     #print("mlmklmlkmkl")
            #     #event_data['ProcessGuid'] = event_elem['_source']['winlog']['event_data']['SourceProcessGUID']
            # if event_data['event_ID'] == 4625:
            #     event_data['event'] = "logon_failed"
            # if event_data['event_ID'] == 4624:
            #     event_data['event'] = "logon_success"#event_elem['_source']['winlog']['event_data']['LogonGuid']
            # if event_data['event_ID'] == 3011:
            #     event_data['event'] = "DNS_Network_Service"
            # if event_data['event_ID'] == 800:
            #     event_data['event'] = "Powershell"
            # if event_data['event_ID'] == 5156:
            #     event_data['event'] = "Filtering Platform Connection"
            #     #print(event_elem['_source']['winlog']['event_data']['Application'].split('\\')[-1])
            #     #print("51565156")
            #     id_app = (event_elem['_source']['winlog']['event_data']['ProcessID'],event_elem['_source']['winlog']['event_data']['Application'].split('\\')[-1].lower())
            #     #print(type(id_app))
            #     #print(id_app)
            #     # if id_app == (10800, 'psexec64.exe'):
            #     #     #print()
            #     #     #print("True")
            #     #     print(processid_dic)
            #     #     if id_app in processid_dic:
                       
            #     #         print("TrueTrue")
            #     #         break
                    
                    
            #     # if (10800, 'psexec64.exe') in processid_dic:
            #     #     print(processid_dic)
            #     #     print("TrueTrue")
            #     #     break
            #     # if id_app in processid_dic:
            #     #     print("666666")
            #     if id_app in processid_dic:
            #         print("kkkkkkkkkkk")
            #         #print(event_elem['_source']['winlog']['event_data']['ProcessID'])
            #         #print(event_elem['_source']['winlog']['event_data']['Application'].split('\\')[-1].lower())
                    
            #         event_data['ProcessGuid'] = processid_dic[(event_elem['_source']['winlog']['event_data']['ProcessID'],event_elem['_source']['winlog']['event_data']['Application'].split('\\')[-1].lower())]
            #         #print(event_data['ProcessGuid'])
            #     #event_elem['_source']['winlog']['event_data']['ProcessID']#,event_elem['_source']['winlog']['event_data']['Application']
            # if event_data['event_ID'] == 3008:
            #     event_data['event'] = "DNS"
            #     if event_elem['_source']['winlog']['process']['pid'] in processid_dic:
            #         event_data['ProcessGuid'] = processid_dic[event_elem['_source']['winlog']['process']['pid']]
            # if event_data['event_ID'] == 4702:
            #     event_data['event'] = "Audit Access"
            #     if 'ParentProcessId' in event_elem['_source']['winlog']['event_data']:
            #         if (event_elem['_source']['winlog']['event_data']['ParentProcessId']) in processid_dic:
            #             event_data['ProcessGuid'] = processid_dic[event_elem['_source']['winlog']['event_data']['ParentProcessId']]
                #if (event_data['ProcessId'],event_data['Application']) in processid_dic:
                

            # if 'Image' in event_elem['_source']['winlog']['event_data']:
            #     event_data['Image'] = event_elem['_source']['winlog']['event_data']['Image']#ParentProcessGuid
            # if 'CommandLine' in event_elem['_source']['winlog']['event_data']:
            #     event_data['ImageLoaded'] = event_elem['_source']['winlog']['event_data']['CommandLine']
            # event_data['ProcessGuid'] = event_elem['_source']['winlog']['event_data']['ProcessGuid']
            # event_data['ParentImage'] = event_elem['_source']['winlog']['event_data']['ParentImage']#ParentProcessGuid
            # event_data['ParentProcessGuid'] = event_elem['_source']['winlog']['event_data']['ParentProcessGuid']#Image
        

    
        #     if event_data['ProcessGuid'] not in guid:
        #         guid.append(event_data['ProcessGuid'])

        # event_data['event_ID'] = event_elem['EventID']
        # event_data['TimeCreated'] = 0
        # #print(event_elem['EventID'])
        # if 'SourceImage' in event_elem:
        #     event_data['Source_image']= event_elem['SourceImage']
        # if 'Image' in event_elem:
        #     event_data['Image'] = event_elem['Image']
        # if 'SourceImage' not in event_elem and 'Image' not in event_elem:#Error
        #     print('no Image')
        #     print(event_elem['EventID'])
        #     #print(event_image)
        # if '@timestamp' in event_elem:
        #     event_data['TimeCreated'] = event_elem['@timestamp']#event_elem['EventTime']#TimeCreated
        # else:
        #     print('no TimeCreated')
        #     print(event_elem['EventID'])
        # #print(event_time)
        # if 'ProcessGuid' in event_elem:  #event id 10的都不會有ProcessGuid只有'SourceProcessGUID''TargetProcessGUID'
        #     event_data['ProcessGuid'] = event_elem['ProcessGuid']
        #     if event_data['ProcessGuid'] not in guid:
        #         guid.append(event_data['ProcessGuid'])


        # else:
        #     print(event_elem)
        # elif 'SourceProcessGUID' in event_elem:
        #     print(event_elem['SourceProcessGUID'])#10
        # else:
        #     print('no ProcessGuid')
        #     print(event_elem)#8

        # if 'SourceProcessGUID' in event_elem:
        #     #print(event_elem['SourceImage'])
        #     event_data['SourceProcessGUID'] = event_elem['SourceProcessGUID']
        #     if event_data['SourceProcessGUID'] not in guid:
        #         guid.append(event_data['SourceProcessGUID'])
        # if 'TargetProcessGUID' in event_elem:
        #     #print(event_elem['SourceImage'])
        #     event_data['TargetProcessGUID'] = event_elem['TargetProcessGUID']
        #     if event_data['TargetProcessGUID'] not in guid:
        #         guid.append(event_data['TargetProcessGUID'])
        # if 'ProcessGuid' not in event_elem and 'SourceProcessGUID' not in event_elem and 'TargetProcessGUID' not in event_elem:
        #     print("no ProcessGuid")
        #     print(event_elem['EventID'])
        #
        #"""
        #if 'ProcessGuid' in event_data:
        #    guid.append(event_data['ProcessGuid'])
        #elif 'SourceProcessGUID' in event_data:
        #    guid.append(event_data['SourceProcessGUID'])
        #else:
        #    if int(event_data['event_ID']) not in beside_sysmon:
        #        beside_sysmon.append(int(event_data['event_ID']))
            #print("no ProcessGuid")
            #print(event_data['event_ID'])
        #"""
        # for field in system_field:
        #     if field == 'TimeCreated':
        #         event_data[field] = event_elem.find(f'ns:System/ns:{field}', namespace).get('SystemTime')
        #         # event_data['TimeCreated'] = event_elem.find('ns:System/ns:TimeCreated', namespace).get('SystemTime')
        #     elif field == 'Security UserID':
        #         event_data[field] = event_elem.find("ns:EventData/ns:Data[@Name='User']", namespace).text
        #         # event_data['TimeCreated'] = event_elem.find('ns:System/ns:TimeCreated', namespace).get('SystemTime')
        #     elif field == 'Execution ProcessID':
        #         event_data[field] = event_elem.find(".//ns:Execution", namespace).get("ProcessID")
        #     elif field == 'Execution ThreadID':
        #         event_data[field] = event_elem.find(".//ns:Execution", namespace).get("ThreadID")
        #     elif field == 'Provider Name':
        #         event_data[field] = event_elem.find(".//ns:Provider", namespace).get("Name")
        #     elif field == 'Provider Guid':
        #         event_data[field] = event_elem.find(".//ns:Provider", namespace).get("Guid")
        #     elif event_elem.find(f'ns:System/ns:{field}', namespace) is not None:
        #         event_data[field] = event_elem.find(f'ns:System/ns:{field}', namespace).text

        # for EventData in event_id_dict[event_ID]['EventData']:
        #     if event_data['EventName'] == 'TimeCreated':
        #         event_data[EventData] = event_elem.find(f'ns:EventData/ns:Data[@Name="{EventData}"]', namespace).get('SystemTime')
        #     elif event_elem.find(f'ns:EventData/ns:Data[@Name="{EventData}"]', namespace) is not None:
        #         event_data[EventData] = event_elem.find(f'ns:EventData/ns:Data[@Name="{EventData}"]', namespace).text
        


        # Convert timestamp to datetime for better handling
        if event_data['TimeCreated'] != 0:
            # if event_data['event_ID'] == 10:
            #     print(event_data)
            timestamp_str = event_data['TimeCreated'].split('.')[0] + 'Z'
            timestamp = datetime.strptime(timestamp_str,"%Y-%m-%dT%H:%M:%S%z" )   #"%Y-%m-%d %H:%M:%SZ"
            timestamp_key = ('-',timestamp)
            if 'ProcessGuid' in event_data:
                timestamp_key = (event_data['ProcessGuid'], timestamp)
            elif 'SourceProcessGUID' in event_data:#event id 10
                #print("jiojiojiojiojio")
                timestamp_key = (event_data['SourceProcessGUID'], timestamp)
                #timestamp_key = (event_data['TargetProcessGUID'], timestamp)
            elif 'ProcessID_app' in event_data:#event id 10
                #print("jiojiojiojiojio")
                timestamp_key = (str(event_data['ProcessID_app']), timestamp)
                #timestamp_key = (event_data['TargetProcessGUID'], timestamp)      
            else:#event id 8
                if int(event_data['event_ID']) not in beside_sysmon:
                   beside_sysmon.append(int(event_data['event_ID']))
                timestamp_key = (event_data['event_ID'], timestamp)       

            if timestamp_key not in events:
                events[timestamp_key] = []

            events[timestamp_key].append(event_data)
    #print("processid_dic",processid_dic)    
    return events ,guid

# Load JSON file
filename = 'exchange2_log.json'#'logdumper-main/lockbit_host2.json'
with open(filename, 'r') as json_file:
    log_list = json.load(json_file)
    
# for title, content in data_dictionary.items():
#     if 'log' in content:
#         print(f"Content of {title}:")
#         #guid = []
sysmon_events ,guid_list = parse_sysmon_log(log_list)
print(beside_sysmon)

#print(sysmon_events)
#print(guid_list)
# for content in log_list:
#     print(content)
#     sysmon_events ,guid_list = parse_sysmon_log(content)
#     break
    
#filtered_dictionary = {title: content for title, content in data_dictionary.items() if 'log' in content}


# for title, content in filtered_dictionary.items():
#     if 'log' not in content:
#         print(f"No log found for {title}. ")

# # for title, content in filtered_dictionary.items():
# #     #if 'log' in content:
# #     print(f"Content of {title}:")
# #     #guid = []
# #     # for i in content['log']:
# #     #     print(i)
# #     #     break
    
# #     # for i in content['log']:
# #     #     if 'ProcessGuid' in i:
# #     #         if i['ProcessGuid'] not in guid:
# #     #             guid.append(i['ProcessGuid'])
# #     #     elif 'SourceProcessGUID' in i:
# #     #         if i['SourceProcessGUID'] not in guid:
# #     #             guid.append(i['SourceProcessGUID'])
# #     #     else:
# #     #         print("no guid")
# #     #print(guid)
# #     sysmon_events ,guid_list = parse_sysmon_log(content['log'])
# Dictionary to store correlated events by GUID    
correlated_events_dict = defaultdict(list)

for timestamp_key, related_events in sysmon_events.items():
    #print(timestamp_key)
    # Sort related events by timestamp
    related_events = sorted(related_events, key=lambda x: x['TimeCreated'])

    # Store correlated events in the dictionary
    correlated_events_dict[timestamp_key[0]].extend(related_events)

    print(f"\nCorrelated Events for GUID {timestamp_key[0]}:")
    for index, event in enumerate(related_events, start=1):
        print(f"\nEvent {index}:")
        print("EventID:", event['event_ID'])
        if 'Image' in event:
            print("Image:", event['Image'])
        # if 'Source_image' in event:
        #     print("SourceImage:", event['Source_image'])
        print("TimeCreated:", event['TimeCreated'])
        if 'ProcessGuid' in event:
            print("ProcessGuid:", event['ProcessGuid'])
        if 'LogonGuid' in event:
            print("LogonGuid:", event['LogonGuid'])
        if 'DetectionID' in event:
            print("DetectionID:", event['DetectionID'])
            
        # if "SourceAddress" in event:
        #     print("SourceAddress:", event["SourceAddress"])
        # if 'TargetProcessGUID' in event:
        #     print("TargetProcessGUID:", event['TargetProcessGUID'])




        # if 'SourceProcessGUID' in event:
        #     print("SourceProcessGUID:", event['SourceProcessGUID'])
        # if 'TargetProcessGUID' in event:
        #     print("TargetProcessGUID:", event['TargetProcessGUID'])
# content['log'] = correlated_events_dict
# content['guid'] = guid_list
    #print(content['log'])
    #break
    # else:  #RuntimeError: dictionary changed size during iteration
    #     print(f"No log found for {title}. Delete")
    #     del data_dictionary[title]


# write_filename = "parse_train_data.json"
# with open(write_filename, 'w', encoding='utf-8')  as json_write:
#     json.dump(filtered_dictionary, json_write)
    # Save dictionary to JSON file
# filename = os.path.basename(xml_file_path)
# filename_without_extension, _ = os.path.splitext(filename)
# json_filename = filename_without_extension + ".json"
with open("exchange2_correlated.json", 'w') as json_file:
    json.dump(correlated_events_dict, json_file)




# def query_guid(correlated_events_dict, query_guid_list):
#     for query_guid in query_guid_list:
#         if query_guid in correlated_events_dict:
#             print(f"\nCorrelated Events for GUID {query_guid}:")
#             for index, event in enumerate(correlated_events_dict[query_guid], start=1):
                
#                 # print all detail log information
#                 '''
#                 event_id = int(event['EventID'])
#                 print(f"\n\nEvent",event_id, ": ",event['EventName'])
#                 print()
#                 for filed in system_field:
#                     print(filed,': ',event[filed])
                    

#                 for EventData in event_id_dict[event_id]['EventData']:
#                     print(EventData,': ', event[EventData])
#                 '''
#                 # print partial log information
#                 print(f"\nEvent:",event_id_dict[int(event['EventID'])]['EventName'])
#                 print("EventID:", event['EventID'])
#                 #print("ProcessID:", event['Execution ProcessID'])
#                 print("Image:", event['Image'])
#                 if 'ImageLoaded' in event:
#                     print("ImageLoaded:", event['ImageLoaded'])
#                 if 'TargetFilename' in event:
#                     print("TargetFilename:", event['TargetFilename'])
#                 if 'ParentImage' in event:
#                     print("ParentImage:", event['ParentImage'])
#                 if 'ParentProcessGuid' in event:
#                     print("'ParentProcessGuid:", event['ParentProcessGuid'])
#                 if 'EventType' in event:
#                     print("EventType:", event['EventType'])
#                 if 'PipeName' in event:
#                     print("PipeName:", event['PipeName'])


                
#         else:
#             print(f"No correlated events found for GUID {query_guid}.")

'''
#Print the stored events for demonstration purposes
# for guid, events in correlated_events_dict.items():
#     print(f"\nCorrelated Events for GUID {guid}:")
#     for index, event in enumerate(events, start=1):
#         print(f"\nEvent {index}:")
#         print("EventID:", event['EventID'])
#         print("EventName:", event['EventName'])
#         #print("Level:", event['Level'])
#         #print("Task:", event['Task'])
#         print("TimeCreated:", event['TimeCreated'])
#         print("GUID:", event['ProcessGuid'])
#         print("ProcessID:", event['Execution ProcessID'])
#         print("Image:", event['Image'])

#print(correlated_events_dict['{9ac8100c-a3ef-65a8-753e-000000004a00}'])
'''  
def query_guid(correlated_events_dict, query_guid_list):
    for query_guid in query_guid_list:
        if query_guid in correlated_events_dict:
            print(f"\nCorrelated Events for GUID {query_guid}:")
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
                if 'ImageLoaded' in event:
                    print("ImageLoaded:", event['ImageLoaded'])
                if 'TargetFilename' in event:
                    print("TargetFilename:", event['TargetFilename'])
                if 'ParentImage' in event:
                    print("ParentImage:", event['ParentImage'])
                if 'ParentProcessGuid' in event:
                    print("ParentProcessGuid:", event['ParentProcessGuid'])
                if 'EventType' in event:
                    print("EventType:", event['EventType'])
                if 'PipeName' in event:
                    print("PipeName:", event['PipeName'])
                # if 'TargetFilename' in event:
                #     print("TargetFilename:", event['TargetFilename'])


                
        else:
            print(f"No correlated events found for GUID {query_guid}.")
def query_event_id(correlated_events_dict, query_event_id):
    found_events = []
    for guid, events in correlated_events_dict.items():
        for event in events:
            if event['event_ID'] == query_event_id:
                found_events.append((guid, event))

    if found_events:
        print(f"\nCorrelated Events for EventID {query_event_id}:")
        for guid, event in found_events:
            print(f"\nGUID: {guid}")
            # print("EventID:", event['EventID'])
            # print("Level:", event['Level'])
            # print("Task:", event['Task'])
            # print("Opcode:", event['Opcode'])
            # print("Channel:", event['Channel'])
            # print("TimeCreated:", event['TimeCreated'])
            # print("ProcessID:", event['ProcessID'])
            # print("Image:", event['Image'])
            # if 'ImageLoaded' in event:
            #         print("ImageLoaded:", event['ImageLoaded'])
            # if 'TargetFilename' in event:
            #     print("TargetFilename:", event['TargetFilename'])
            # if 'ParentImage' in event:
            #     print("ParentImage:", event['ParentImage'])
            # if 'EventType' in event:
            #     print("EventType:", event['EventType'])
            # if 'PipeName' in event:
            #     print("PipeName:", event['PipeName'])
            event_id = int(event['event_ID'])
            print(f"\nEvent",event_id, ": ",event['EventName'])
            print()
            for field in system_field:
                print(field,': ', event[field])
                

            for EventData in event_id_dict[event_id]['EventData']:
                print(EventData,': ', event[EventData])
                    
    else:
        print(f"No correlated events found for EventID {query_event_id}.")

    # EventName to EvenID mapping
def print_event_id(event_name):
    for event_id, event_info in event_id_dict.items():
        if event_info['EventName'] == event_name:
            print(f"EventName: {event_name}, EventID: {event_id}")
            return str(event_id)
    else:
        return event_name
print(beside_sysmon)

'''
query_string = input("Query Keyword or EventID:")
query_string = print_event_id(query_string)
#print(query_string)
if query_string.isdigit():
    query_event_id(correlated_events_dict, query_string)
else:
    matching_guids = [guid for guid, events in correlated_events_dict.items() if any(
                                                                                        event_item is not None and query_string.lower() in str(event_item).lower()
                                                                                        for event in events 
                                                                                        for event_item in event.values()
                                                                                    )
                    ]

    print(f"\nGUIDs where '{query_string}' is present: {matching_guids}")
    query_guid(correlated_events_dict, matching_guids)

'''

# print("=============================================")
# query_list = ["{852a2b86-3cc4-6543-ea04-000000000a00}","{852a2b86-3ccb-6543-0c05-000000000a00}","{852a2b86-3cca-6543-0b05-000000000a00}","{852a2b86-3cc9-6543-f004-000000000a00}","{852a2b86-3cc9-6543-ef04-000000000a00}","{852a2b86-3cc9-6543-ee04-000000000a00}","{852a2b86-3cbd-6543-da04-000000000a00}","{852a2b86-3cbc-6543-d904-000000000a00}","{852a2b86-fdeb-652d-9301-000000000a00}"]
# for query_string in query_list:
#     print("Query Keyword :",query_string)
#     # matching_guids = [guid for guid, events in correlated_events_dict.items() if any(
#     #                                                                                     event_item is not None and query_string.lower() in str(event_item).lower()
#     #                                                                                     for event in events 
#     #                                                                                     for event_item in event.values()
#     #                                                                                 )
#     #                 ]

#     # print(f"\nGUIDs where '{query_string}' is present: {matching_guids}")
#     query_guid(correlated_events_dict, [query_string])

# print(len(log_list))
