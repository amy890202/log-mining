import json
import os
from datetime import datetime
# Load the JSON data from the file
with open('DC_correlated.json') as f:
    data = json.load(f)

with open('DC_detection_guid.json') as f:
    detection = json.load(f)
# for process_guid, process_list in data.items():
#     print(f"Process Sequence: {process_guid}")
#     parent = []
#     #parent_process = []
#     image = []
#     for process in process_list:
#         # Extract parent process and image
#         if [process.get("ParentProcessGuid"), process.get("ParentImage", "Unknown")] not in parent and process.get("ParentProcessGuid") is not None:
#             parent.append([process.get("ParentProcessGuid"), process.get("ParentImage", "Unknown")])
#         if process.get("Image") not in image:
#             image.append(process.get("Image"))
#         #parent_process = process.get("ParentImage", "Unknown")
#         #image = process.get("Image", "Unknown")
#     print(f"Parent: {parent},  Image: {image}")
    
# Dictionary to store process GUIDs and their corresponding image names
process_image_names = {}

# Extract image names for each process sequence
for guid in data:
    events = data[guid]
    for event in events:
        process_guid = event.get('ProcessGuid')
        image_name = event.get('Image')
        if process_guid and image_name and process_guid not in process_image_names:
            process_image_names[process_guid] = image_name
        parent_process_guid = event.get('ParentProcessGuid')
        parent_image_name = event.get('ParentImage')
        if parent_process_guid and parent_image_name and parent_process_guid not in process_image_names:
            process_image_names[parent_process_guid] = parent_image_name
        source_process_guid = event.get('SourceProcessGUID')
        source_image_name = event.get('SourceImage')
        if source_process_guid and source_image_name and source_process_guid not in process_image_names:
            process_image_names[source_process_guid] = source_image_name
        target_process_guid = event.get('TargetProcessGUID')
        target_image_name = event.get('TargetImage')
        if target_process_guid and target_image_name and target_process_guid not in process_image_names:
            process_image_names[target_process_guid] = target_image_name


#print(process_image_names)
guid_tactic = {}
guid_technique = {}
for i in detection:
    guid_tactic[i[0]] = i[1]
    guid_technique[i[0]] = i[2]
# print(guid_tactic)
# print("guid_tactic")
detection_parent_path = []
for detection_event in detection:
    eventguid = detection_event[0] 
    parent_process = None
    parent_path = []
    for log in data[eventguid]:
        if eventguid not in parent_path:
            parent_path.append(eventguid)
        process = log
        if process.get("ParentProcessGuid") is not None:
            parent_process_guid = process.get("ParentProcessGuid")
        elif process.get("SourceProcessGUID") is not None:
            parent_process_guid = process.get("SourceProcessGUID")
        while parent_process_guid is not None:
            if parent_process_guid not in parent_path:
                parent_path.append(parent_process_guid)
            if parent_process_guid in data:
                for parent in data[parent_process_guid]:
                    if parent.get("ParentProcessGuid") is not None:
                        parent_process_guid = parent.get("ParentProcessGuid")
                    elif parent.get("SourceProcessGUID") is not None:
                        parent_process_guid = parent.get("SourceProcessGUID")
            else:
                break 

    detection_parent_path.append(parent_path)
        
            #parent_process_guid = data[parent_process_guid][0].get("ParentProcessGuid")

            #if parent_process is not None and parent_process != process.get("ParentProcessGuid"):
            #    print("Parent process changed from", parent_process, "to", process.get("ParentProcessGuid"), "for process", process.get("Image"))
            #parent_process = process.get("ParentProcessGuid")
#print(detection_parent_path)
detection_child_process = []
for detection_event in detection:
    event_guid = detection_event[0] 
    child_process = None
    child_path = []
    eventguid = event_guid
    tmp = 1
    while tmp: 
        tmp = 0
        for guid,log_list in data.items():
            for log in log_list:
                if "ParentProcessGuid" in log:
                    if eventguid == log.get("ParentProcessGuid"):
                        eventguid = log. get("ProcessGuid")
                        child_path.append(eventguid)
                        tmp = 1
                        break
                elif "SourceProcessGUID" in log:
                    if eventguid == log.get("SourceProcessGUID"):
                        #child_path.append(guid)
                        eventguid = log.get("ProcessGuid")
                        child_path.append(eventguid)
                        tmp = 1
                        break
            if tmp == 1:
                break
    detection_child_process.append(child_path[::-1])

#print("child_process:", detection_child_process)

#filtered_child_list = [item for item in detection_child_process if item] 


#print(len(detection_parent_path))
#print(len(detection_child_process))
for i in range(len(detection_child_process)):
    #print(i, detection_child_process[i], detection_parent_path[i])
    detection_parent_path[i] = detection_child_process[i]+detection_parent_path[i]


def is_subsequence(small_list, large_list):
    # Check if all elements in small_list appear in large_list in the same order
    it = iter(large_list)
    return all(item in it for item in small_list)

# sequences = [
#     ['b', 'c', 'd', 'e'],
#     ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'],
#     ['a'],
#     ['a','h'],
#     ['e', 'f', 'y'],
#     ['x', 'y', 'z'],
# ]

# Create a list of sequences that are not included in any other sequence
non_included_sequences = []

# For each sequence in the list
for seq in detection_parent_path:
    # Check if it is a subsequence of any other longer list
    included_in_other = False
    for other_seq in detection_parent_path:
        if seq != other_seq and len(seq) < len(other_seq):
            if is_subsequence(seq, other_seq):
                included_in_other = True
                break
    
    # If it's not included in any other list, add it to the result
    if not included_in_other:
        non_included_sequences.append(seq)

# Display the sequences that are not included in any other longer list
#print(non_included_sequences)


detection_path = {}
detection_id_time ={}
path_id = 0
for path in non_included_sequences:
    detection_path[path_id] = []

    have_time = 0
    for i in range(len(path)):
        if path[i] in data:
            log_event = data[path[i]]
            for i in log_event:
                if i.get("TimeCreated") is not None:
                    have_time = 1
                    detection_id_time[path_id] = i.get("TimeCreated")
                    break
            if have_time ==1:
                break
    if have_time == 0:
        detection_id_time[path_id] = 0


    for guid in path:
        technique = []
        tactic = []
        if guid in guid_technique:
            technique = guid_technique[guid]
        if guid in guid_tactic:
            tactic = guid_tactic[guid]
        if guid in process_image_names:
            print(process_image_names[guid],guid)
            #print()
            time  = 0
            if guid in data:
                for i in data[guid]:
                    if i.get("TimeCreated") is not None:
                        time = i.get("TimeCreated")
                        break
                
            print(time)
            detection_path[path_id].append([process_image_names[guid],guid,time,tactic,technique])
        else:
            print("Unknown",guid)
            time  = 0
            if guid in data:
                for i in data[guid]:
                    if i.get("TimeCreated") is not None:
                        time = i.get("TimeCreated")
                        break
            detection_path[path_id].append("Unknown",guid,time,tactic,technique)
        
    path_id = path_id + 1
    print()

#print(detection_id_time)
# print(detection_path)
# print("..............")
# 按值（時間）進行排序
sorted_items = sorted(detection_id_time.items(), key=lambda item: item[1])

# 提取排序後的key值列表
sorted_keys = [item[0] for item in sorted_items]

# 顯示排序後的key值
# print(sorted_keys)
# print("============")
# 新的排序後字典

#sorted_data = {}
# 创建一个新的排序后字典
sorted_detection_path = {key: detection_path[key] for key in sorted_keys}

# 打印排序后的字典
#print(sorted_detection_path)
# Function to reverse lists and sort by timestamp
def reverse_and_sort_by_timestamp(data):
    if isinstance(data, dict):
        # First, reverse the order of elements in each list
        reversed_dict = {key: value[::-1] for key, value in data.items()}

        # Then, sort the reversed lists by the timestamp (3rd element in each sub-list)
        sorted_dict = {
            key: sorted(value, key=lambda x: x[2] if len(x) > 2 and isinstance(x[2], str) else '')
            for key, value in reversed_dict.items()
        }

        return sorted_dict
    return data
result = reverse_and_sort_by_timestamp(sorted_detection_path)
#print(result)
#print("..............")
# file_path = "path_DC.json"
# with open(file_path, 'w') as f:
#     json.dump(result, f)#path_output
# print("List has been saved to", file_path)

# detection_list = []
# for key, value in result.items():
#     detection_list.append(value)

max_len ={}
#print(detection_path)

for index, (key, detect) in enumerate(result.items()):
    #print(index, key, value)
    #print(len(value),value)
    #for value in detect:
    value = detect[-1]
    #print(value)
    last = value[1]
    #print(last)
    tmp  = 1
    
    while last is None:#or last == "Unknown":#or last is None
        #last = value[-1][1]
        #print("!!!!!")
        if len(value) > tmp:
            last = value[-1 - tmp]
            #print(last)
    if last in max_len:
        if len(value) > max_len[last][0]:
            max_len[last] = [len(value),key,value[0]]
    else:
        max_len[last] = [len(value),key,value[0]]

#print("max_len:")    
#print(max_len)
#print("............")  
 
query_list = []
for key, value in max_len.items():
    query_list.append(value[1])

    #query_list.append((value[1],value[2]))
#print(query_list)

# query_list = []
# for key, value in detection.items():
#     for i in value:
#         for t in i:
#             query_list.append(t[1])
#print(query_list)

#process_seq = {}

process_seq = {key: result[key] for key in query_list if key in result}
print("==============Process Sequence===============")
for key, value in process_seq.items():
    print(key)
    for i in value:
        print(i)

#print(len(result),len(process_seq))
# process_seq = {}
# for qry in query_list:
#     query = qry[0]
#     path_id_query = int(qry[1])
#     process_seq[query] = []
#     print("Process Sequence for:", query)
#     for path in guid_relation:
#         #print(path)
#         #path_id = get_key_from_value(path_id_dict, path)
#         #print(path_id_query)
#         #print(get_key_from_value(path_id_dict, path))
#         if (query in path or "{"+query+"}" in path) and path_id_query  == get_key_from_value(path_id_dict, path): #and path_id not in seen:
#             for guid in path:
#                 if guid in process_image_names:
#                     file_path = process_image_names[guid]
#                     filename = file_path.split('\\')[-1]
#                     #print(file_path,guid)
#                     print(filename,guid)
#                     process_seq[query].append((process_image_names[guid],guid))
#                 else:
#                     print("Unknown",guid)
#                     process_seq[query].append(("Unknown",guid))
#             #seen.append(path_id)
#     print()



# print(detection_list)
def get_first_values(lst):
    # Get the first value from each inner list
    return [item[0] for item in lst]

def is_subsequence(shorter, longer):
    # Check if shorter is a subsequence of longer
    it = iter(longer)
    return all(any(x == el for el in it) for x in shorter)

def process_dict(detection_dict):
    to_delete = set()
    to_add = []
    keys = list(detection_dict.keys())
    
    # Iterate through key pairs to identify those with the same last first-element
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            key_i = keys[i]
            key_j = keys[j]
            list_i = detection_dict[key_i]
            list_j = detection_dict[key_j]

            first_values_i = get_first_values(list_i)
            first_values_j = get_first_values(list_j)

            last_i = first_values_i[-1]
            last_j = first_values_j[-1]

            # Check if they share the same last first-element
            if last_i == last_j:
                if len(first_values_i) < len(first_values_j):
                    shorter = first_values_i
                    longer = first_values_j
                    key_to_remove = key_i
                else:
                    shorter = first_values_j
                    longer = first_values_i
                    key_to_remove = key_j

                # If the shorter list (excluding the last element) is a subsequence of the longer list
                if is_subsequence(shorter[:-1], longer):
                    # Append the last element of the shorter list to the longer list
# =============================================================================
#                     detection_dict[key_j if key_i == key_to_remove else key_i].append(
#                         detection_dict[key_to_remove][-1]
#                     )
# =============================================================================
                    to_add.append([key_j if key_i == key_to_remove else key_i,detection_dict[key_to_remove][-1]])
                    to_delete.add(key_to_remove)

    # Create the resulting dictionary excluding marked keys
    result_dict = {key: detection_dict[key] for key in keys if key not in to_delete}
    for i in to_add:
        if i[0] in result_dict:
            result_dict[i[0]].append(i[1])
    
    return result_dict


# detection_dict = {
#     "a": [1, 2, 3, 7],
#     "b": [4, 5, 6, 7],
#     "c": [1, 2, 3, 10],
#     "d": [4, 5, 6],
#     "e": [1, 2, 7],
#     "f": [1,2,3,4,5,6,7]
# }
# Process the dictionary and output the result
#print("process_seq = ",process_seq)
output_dict = process_dict(process_seq)
#print(output_dict)
#print(output_dict)
# Function to extract time value
def extract_time(item):
    # Check if the time value is a valid datetime string
    time_value = item[2]
    
    # If it's 0, treat it as the lowest (should sort to the beginning)
    if time_value == 0:
        return (0, 0)  # All zero-time elements should sort first
    
    try:
        # Convert the time string to a datetime object for comparison
        dt = datetime.fromisoformat(time_value.replace('Z', ''))
        return (1, dt)  # Sort valid datetimes after zero-time elements
    except (ValueError, TypeError):
        # If not a valid datetime, sort it among other non-datetime elements
        return (2, 0)  # Treat others as second-tier, sorting after zero-time elements


print("================")
# #print output_dict
for key, value in output_dict.items():
    print(key)
    #sorted_items = sorted(value, key=lambda item: item[2])
    value.sort(key=extract_time)
    for i in value:
        print(i)
file_path = "path_DC.json"
with open(file_path, 'w') as f:
    json.dump(output_dict, f)#path_output
print("Dict has been saved to", file_path)

#print(len(max_len),len(output_dict))
'''
process_relation = []
for process_guid, process_list in data.items():
    #(f"Process Sequence: {process_guid}")
    #parent = []
    #parent_process = []
    #image = []
    parent_process = None
    
    for process in process_list:
        # Extract parent process and image
        if process.get("ParentProcessGuid") is not None:
            if parent_process is not None and parent_process != process.get("ParentProcessGuid"):
                print("Parent process changed from", parent_process, "to", process.get("ParentProcessGuid"), "for process", process.get("Image"))
            parent_process = process.get("ParentProcessGuid")
        elif process.get("SourceProcessGUID") is not None:
            parent_process = process.get("SourceProcessGUID")
            #child_process = process.get("TargetProcessGUID")
    process_relation.append((process_guid, parent_process))
#print(process_relation)
class Process:
    def __init__(self, name):
        self.name = name
        self.parent = None
        self.children = []

def build_process_tree(process_list):
    process_map = {}
    leaf_processes = set()
    for process_name, parent_name in process_list:
        if process_name not in process_map:
            process_map[process_name] = Process(process_name)
        if parent_name not in process_map:
            process_map[parent_name] = Process(parent_name)
        process = process_map[process_name]
        parent = process_map[parent_name]
        process.parent = parent
        parent.children.append(process)
        # If the parent was previously considered a leaf, remove it from the leaf set
        if parent in leaf_processes:
            leaf_processes.remove(parent)
        # If the current process has no children, it's a leaf process
        if not process.children:
            leaf_processes.add(process)
    return process_map, leaf_processes

def find_parents(process):
    parents = []
    current_process = process
    while current_process is not None:
        parents.append(current_process.name)
        current_process = current_process.parent
    return parents

# Example input
# process_relation = [
#     ("processA", "processB"),
#     ("processB", "processC"),
#     ("processC", "processD"),
#     ("processE", "processF"),
#     ("processF", "processH"),
# ]

guid_relation = []
# Build process tree
process_tree, leaf_processes = build_process_tree(process_relation)

# Output parent processes for each leaf process
for leaf_process in leaf_processes:
    parents = find_parents(leaf_process)
    guid_relation.append(parents)

#print(guid_relation)
path_output = []
# guid_relation = output_relationships(process_relation)
path_id = 0
for path in guid_relation:
    #print("Path:")
    path_output.append([])
    for guid in path:
        if guid in process_image_names:
            #print(process_image_names[guid],guid)
            path_output[path_id].append((process_image_names[guid],guid))
        else:
            #print("Unknown",guid)
            path_output[path_id].append(("Unknown",guid))
    path_id += 1
    #print()
#print(path_output)
#print(guid_relation)



# for path in path_output:
#     print(path)
# 定义JSON文件路径
#file_path = 'path_host1.json'



path_id = 0
path_id_dict = {}
for guid_path in guid_relation:
    #print("Path:")
    #path_output.append([])
    path_id_dict[path_id] = guid_path
    path_id += 1
    #print()

# # 使用 dump() 方法将列表写入JSON文件
# with open(file_path, 'w') as f:
#     json.dump(path_output, f)

# print("List has been saved to", file_path)

# Query for a specific GUID
#query = input("Guid:")
def get_key_from_value(dictionary, value):
    for key, val in dictionary.items():
        if val == value:
            return key
    return None


seen =[]

detection_path = {}
for query in detection:
    detection_path[query] = []
    print("Process Sequence for:", query)
    for path in guid_relation:
        #print(path)
        path_id = get_key_from_value(path_id_dict, path)
        if query in path or "{"+query+"}" in path and path_id not in seen :#and query not in detection_path
            for guid in path:
                if guid in process_image_names:
                    file_path = process_image_names[guid]
                    filename = file_path.split('\\')[-1]
                    print(filename)
                    #print(process_image_names[guid],guid)
                    detection_path[query].append((process_image_names[guid],guid,path_id))
                else:
                    print("Unknown",guid)
                    detection_path[query].append(("Unknown",guid,path_id))
            seen.append(path_id)
       # elif query in detection_path:

    print()
#print(detection_path)
detection = {}
for key in detection_path:
    detection[key] = []
    tmp = -1
    seen_path_id = []
    for i in detection_path[key]:
        #print(i)
        if i[2] not in seen_path_id:
            seen_path_id.append(i[2])
            tmp+=1
            detection[key].append([])
            detection[key][tmp].append(i)
        else:
            detection[key][tmp].append(i)

        
print(detection)

max_len ={}
print("=======================================")
#print(detection_path)

for index, (key, detect) in enumerate(detection.items()):
    #print(index, key, value)
    #print(len(value),value)
    for value in detect:
        last = value[0][0]
        tmp  = 1
        
        if last == "Unknown":#or last is None
            #last = value[-1][1]
            #print("!!!!!")
            if len(value) > tmp:
                last = value[0 + tmp]
                #print(last)
        if last in max_len:
            if len(value) > max_len[last][0]:
                max_len[last] = [len(value),key,value[0][2]]
        else:
            max_len[last] = [len(value),key,value[0][2]]

            
print(max_len)
print("............")      
    
query_list = []
for key, value in max_len.items():
    query_list.append((value[1],value[2]))
#print(query_list)

# query_list = []
# for key, value in detection.items():
#     for i in value:
#         for t in i:
#             query_list.append(t[1])
print(query_list)



process_seq = {}
for qry in query_list:
    query = qry[0]
    path_id_query = int(qry[1])
    process_seq[query] = []
    print("Process Sequence for:", query)
    for path in guid_relation:
        #print(path)
        #path_id = get_key_from_value(path_id_dict, path)
        #print(path_id_query)
        #print(get_key_from_value(path_id_dict, path))
        if (query in path or "{"+query+"}" in path) and path_id_query  == get_key_from_value(path_id_dict, path): #and path_id not in seen:
            for guid in path:
                if guid in process_image_names:
                    file_path = process_image_names[guid]
                    filename = file_path.split('\\')[-1]
                    #print(file_path,guid)
                    print(filename,guid)
                    process_seq[query].append((process_image_names[guid],guid))
                else:
                    print("Unknown",guid)
                    process_seq[query].append(("Unknown",guid))
            #seen.append(path_id)
    print()


    #break

# for path in detection_path:
#     print(path)


#print(seen)
print(process_seq) 

file_path = 'path_DC.json'#path_host1.json

# 使用 dump() 方法将列表写入JSON文件
with open(file_path, 'w') as f:
    json.dump(process_seq, f)#path_output

print("List has been saved to", file_path)


'''
'''
def get_common_prefix(seq1, seq2):
    # Function to get the common prefix between two sequences
    common_prefix = []
    for s1, s2 in zip(seq1, seq2):
        if s1 == s2:
            common_prefix.append(s1)
        else:
            break
    return common_prefix


def find_unique_prefixes(sequences):
    # Set to store common prefixes among pairs of sequences
    all_prefixes = set()

    # Find common prefixes among all pairs of sequences
    for i in range(len(sequences)):
        for j in range(i + 1, len(sequences)):
            prefix = get_common_prefix(sequences[i], sequences[j])
            if prefix:
                all_prefixes.add(tuple(prefix))

    # Sort prefixes by length (shortest to longest)
    sorted_prefixes = sorted(all_prefixes, key=len)

    unique_prefixes = []

    for prefix in sorted_prefixes:
        # Only add if it's not contained within another longer prefix
        if not any(
            existing[:len(prefix)] == tuple(prefix)
            for existing in unique_prefixes
        ):
            unique_prefixes.append(list(prefix))

    # Also add unique sequences with no common prefix
    # Check each original sequence against all unique prefixes
    for seq in sequences:
        if not any(
            all(x == y for x, y in zip(seq, prefix))
            for prefix in unique_prefixes
        ):
            unique_prefixes.append(seq)

    return unique_prefixes


# def get_subsequences(sequence):
#     """
#     Generates all possible contiguous subsequences for a given sequence.
#     """
#     subsequences = set()
#     n = len(sequence)
#     # Generate all possible contiguous subsequences
#     for start in range(n):
#         for end in range(start + 1, n + 1):
#             subsequences.add(tuple(sequence[start:end]))
#     return subsequences


# def has_duplicate_subsequence(sequences):
#     # Use a set to keep track of seen subsequences
#     seen_subsequences = set()

#     for sequence in sequences:
#         # Get all subsequences of the current sequence
#         current_subsequences = get_subsequences(sequence)

#         # Check if any of the current subsequences have been seen before
#         for subsequence in current_subsequences:
#             if subsequence in seen_subsequences:
#                 return True  # Duplicate subsequence found

#         # Add the new subsequences to the set of seen subsequences
#         seen_subsequences.update(current_subsequences)

#     return False  # No duplicate subsequences found
def get_contiguous_subsequences(sequence):
    """
    Generate all contiguous subsequences from a given sequence.
    """
    n = len(sequence)
    subsequences = set()
    
    for start in range(n):
        for end in range(start + 1, n + 1):
            subsequences.add(tuple(sequence[start:end]))
    
    return subsequences


def has_duplicate_subsequence(sequences, min_length=2):
    """
    Check if any contiguous subsequence of length >= min_length is repeated across sequences.
    """
    subsequence_count = {}  # Dictionary to count each subsequence

    for sequence in sequences:
        current_subsequences = get_contiguous_subsequences(sequence)

        for subsequence in current_subsequences:
            if len(subsequence) >= min_length:  # Check subsequences of at least the minimum length
                if subsequence in subsequence_count:
                    subsequence_count[subsequence] += 1
                else:
                    subsequence_count[subsequence] = 1

    # Check if any subsequence has a count greater than 1
    for count in subsequence_count.values():
        if count > 1:
            return True

    return False


sequences = []

process_name_guid_map={}

for index,(key,value) in enumerate(sorted_detection_path.items()):
    sequences.append([])
    for i in value[::-1]:
        if i[0] != "Unknown":
            sequences[index].append(i[0])#Name
            process_name_guid_map[i[0]] = i[1]

    

print(sequences)
    #for i in seq[1]:
    #    sequences[key].append(i[1])

#print(sequences)

# for i in sequences:
#     i = i[::-1]
original = sequences
print("======")
# Find unique prefixes
while has_duplicate_subsequence(sequences):
    sequences = find_unique_prefixes(sequences)
    #print(sequences)
print("======")
print(sequences)
# print(original)
common_prefix = sequences
print("======")
final_path = {}
common_prefix_id = 0
for i in common_prefix:
    #print(str(i))
    
    final_path[common_prefix_id] = i
    #  for j in i:
    #     if j in process_image_names:
    #         final_path[common_prefix_id] = (j,process_image_names(j))
    #     else:
    #         final_path[common_prefix_id] = (j,"Unknown")
    common_prefix_id += 1

# Function to extract suffixes from a list of sequences given a prefix
def extract_suffixes(sequences, prefix):
    prefix_length = len(prefix)
    suffixes = []
    for seq in sequences:
        if seq[:prefix_length] == prefix:
            suffixes.append(seq[prefix_length:])
    
    return suffixes



# Function to generate the formatted output for common prefixes and their unique suffixes
def generate_output(common_prefixes, sequences):
    output = []
    prefix_id = 0
    for prefix in common_prefixes:
        prefix_str = "->".join(prefix)
        suffixes = extract_suffixes(sequences, prefix)
        final_path[prefix_id].append(suffixes)
        prefix_id += 1
        # Find unique suffixes as a set of tuples to avoid duplicates
        unique_suffixes = set(tuple(suffix) for suffix in suffixes if suffix)

        if not unique_suffixes:
            # If there are no suffixes, output just the common prefix
            output.append(prefix_str)
        elif len(unique_suffixes) == 1:
            # If there's only one suffix, append it directly to the prefix
            only_suffix = list(unique_suffixes.pop())
            output.append(prefix_str + "->" + "->".join(only_suffix))
        else:
            # If there are multiple suffixes, list them in parentheses
            suffix_strs = ["->" + "->".join(list(suffix)) for suffix in unique_suffixes]
            output.append(prefix_str + "\n(" + ",\n ".join(suffix_strs) + ")")

    return "\n".join(output)

# Generate the expected output
final_output = generate_output(common_prefix, original)

print("====================")
print(final_output)
#print(final_path)

def replace_guids(data, guid_map):
    if isinstance(data, list):
        return [replace_guids(item, guid_map) for item in data]
    elif isinstance(data, dict):
        return {key: replace_guids(value, guid_map) for key, value in data.items()}
    elif isinstance(data, str) and data in guid_map:
        return guid_map[data]
    return data

# Replace GUIDs with corresponding process names
final_path_guid = replace_guids(final_path, process_name_guid_map)

print(final_path_guid)

# final_path_guid = final_path

# for key,value in final_path.items():
#     for i in value:
#         if type(i) == list:
#             for j in i:
#                 for k in j:
#                     if k in process_name_guid_map:
#                         final_path_guid[key].append(process_name_guid_map[k])
#                     else:
#                         final_path_guid[key].append("Unknown")
#         else:
#             if i in process_name_guid_map:
#                 final_path_guid[key].append(process_name_guid_map[i])
#             else:
#                 final_path_guid[key].append("Unknown")

# 使用 dump() 方法将列表写入JSON文件
with open("final_path_DC.json", 'w') as f:
    json.dump(final_path_guid, f)#path_output
# 使用 dump() 方法将列表写入JSON文件

print("====================")
#search duplicate path by guid
# for key,value in final_path.items():
#     print(key)
#     for i in value:
#         if type(i) == list:
#             for j in i:
#                 print("<sub>")
#                 for k in j:
#                     if k in process_image_names:
#                         print(process_image_names[k],k)
#                     else:
#                         print("Unknown",j)
#                 print("</sub>")
                
#         else:
#             if i in process_image_names:
#                 print(process_image_names[i],i)
#             else:
#                 print("Unknown",i)
#         print()
    

for key,value in final_path.items():
    print(key)
    for i in value:
        if type(i) == list:
            for j in i:
                print("<sub>")
                for k in j:
                    print(k)
                print("</sub>")
                
        else:
            print(i)
        print()
    

'''
file_path = "image_process_name_DC.json"
with open(file_path, 'w') as f:
    json.dump(process_image_names, f)#path_output
print("Dict has been saved to", file_path)
