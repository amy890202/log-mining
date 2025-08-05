import json

# Load the JSON data from the file
with open('exchange1_detect.json') as f:
    detection_data = json.load(f)
print(len(detection_data))
#print(detection_data[0])
# Extract anomaly points
process_guid_list = []
detection_dict = {}
for data in detection_data:
    detection_id = data["_id"]
    detection_name = data["_source"]["detection"]["information"]["name"]
    #detection_description = data["_source"]["detection"]["information"]["description"]
    item = [detection_id,detection_name]
    extracted_anomaly_points = data["_source"]["detection"]["detail"]["extracted_anomaly_points"]
    if "ttp" in data["_source"]["detection"]["detail"]:
        technique = data["_source"]["detection"]["detail"]["ttp"]["technique"]
        tactic = data["_source"]["detection"]["detail"]["ttp"]["tactic"]
    else:
        technique = []
        tactic = []
        #print(data["_source"]["detection"]["detail"])
    #print(data["_source"]["detection"]["detail"]["ttp"]["technique"])
    #print(data["_source"]["detection"]["detail"]["ttp"]["tactic"])
    # Print anomaly points
    for point in extracted_anomaly_points:
        if 'process_guid' in point:
            #print('process_guid', point["process_guid"])
            if point["process_guid"] not in process_guid_list:
                item.append(point["process_guid"])
                technique_list = []
                tactic_list = []
                for tech_point in technique:
                    technique_list.append(tech_point["name"])
                for tactic_point in tactic:
                    tactic_list.append(tactic_point["name"])
                item.append(tactic_list)
                item.append(technique_list)
                
                    # item.append(ttp_point['tactic'][0]['name'])
                    # else:
                    #     item.append('None')
                    # if 'technique' in ttp_point:
                    #     print('technique', ttp_point)
                    #     item.append(ttp_point['technique'][0]['name'])
                    # else:
                    #     item.append('None')
                #process_guid_list.append(item)
                #process_guid_list.append(point["process_guid"])
        else:
            #pass
            print('no process_guid',point)
            #process_guid_list.append([detection_id])
    process_guid_list.append(item)
    detection_dict[detection_id] = item
        #print()


# print the list of process GUIDs
# for i in process_guid_list:
#     print(i) 
for i ,k in detection_dict.items():
    print(i ," : ",k)

# Specify the file path
file_path = "exchange1_detection_guid.json"

# Write the list to a JSON file
with open(file_path, "w") as json_file:
    json.dump(process_guid_list, json_file)


file_path = "exchange1_detection_id.json"
# Write the list to a JSON file
with open(file_path, "w") as json_file:
    json.dump(detection_dict, json_file)
