import json
import os

# # Load the JSON data from the file
# with open('host2_correlated.json') as f:
#     data = json.load(f)

# with open('host2_detection_guid.json') as f:
#     detection = json.load(f)
# # for process_guid, process_list in data.items():
# #     print(f"Process Sequence: {process_guid}")
# #     parent = []
# #     #parent_process = []
# #     image = []
# #     for process in process_list:
# #         # Extract parent process and image
# #         if [process.get("ParentProcessGuid"), process.get("ParentImage", "Unknown")] not in parent and process.get("ParentProcessGuid") is not None:
# #             parent.append([process.get("ParentProcessGuid"), process.get("ParentImage", "Unknown")])
# #         if process.get("Image") not in image:
# #             image.append(process.get("Image"))
# #         #parent_process = process.get("ParentImage", "Unknown")
# #         #image = process.get("Image", "Unknown")
# #     print(f"Parent: {parent},  Image: {image}")
    
# # Dictionary to store process GUIDs and their corresponding image names
# process_image_names = {}

# # Extract image names for each process sequence
# for guid in data:
#     events = data[guid]
#     for event in events:
#         process_guid = event.get('ProcessGuid')
#         image_name = event.get('Image')
#         if process_guid and image_name and process_guid not in process_image_names:
#             process_image_names[process_guid] = image_name
#         parent_process_guid = event.get('ParentProcessGuid')
#         parent_image_name = event.get('ParentImage')
#         if parent_process_guid and parent_image_name and parent_process_guid not in process_image_names:
#             process_image_names[parent_process_guid] = parent_image_name
#         source_process_guid = event.get('SourceProcessGUID')
#         source_image_name = event.get('SourceImage')
#         if source_process_guid and source_image_name and source_process_guid not in process_image_names:
#             process_image_names[source_process_guid] = source_image_name
#         target_process_guid = event.get('TargetProcessGUID')
#         target_image_name = event.get('TargetImage')
#         if target_process_guid and target_image_name and target_process_guid not in process_image_names:
#             process_image_names[target_process_guid] = target_image_name


# #print(process_image_names)

# process_relation = []
# for process_guid, process_list in data.items():
#     #(f"Process Sequence: {process_guid}")
#     #parent = []
#     #parent_process = []
#     #image = []
#     parent_process = None
    
#     for process in process_list:
#         # Extract parent process and image
#         if process.get("ParentProcessGuid") is not None:
#             if parent_process is not None and parent_process != process.get("ParentProcessGuid"):
#                 print("Parent process changed from", parent_process, "to", process.get("ParentProcessGuid"), "for process", process.get("Image"))
#             parent_process = process.get("ParentProcessGuid")
#         elif process.get("SourceProcessGUID") is not None:
#             parent_process = process.get("SourceProcessGUID")
#             #child_process = process.get("TargetProcessGUID")
#     process_relation.append((process_guid, parent_process))
# #print(process_relation)
# class Process:
#     def __init__(self, name):
#         self.name = name
#         self.parent = None
#         self.children = []

# def build_process_tree(process_list):
#     process_map = {}
#     leaf_processes = set()
#     for process_name, parent_name in process_list:
#         if process_name not in process_map:
#             process_map[process_name] = Process(process_name)
#         if parent_name not in process_map:
#             process_map[parent_name] = Process(parent_name)
#         process = process_map[process_name]
#         parent = process_map[parent_name]
#         process.parent = parent
#         parent.children.append(process)
#         # If the parent was previously considered a leaf, remove it from the leaf set
#         if parent in leaf_processes:
#             leaf_processes.remove(parent)
#         # If the current process has no children, it's a leaf process
#         if not process.children:
#             leaf_processes.add(process)
#     return process_map, leaf_processes

# def find_parents(process):
#     parents = []
#     current_process = process
#     while current_process is not None:
#         parents.append(current_process.name)
#         current_process = current_process.parent
#     return parents

# # Example input
# # process_relation = [
# #     ("processA", "processB"),
# #     ("processB", "processC"),
# #     ("processC", "processD"),
# #     ("processE", "processF"),
# #     ("processF", "processH"),
# # ]

# guid_relation = []
# # Build process tree
# process_tree, leaf_processes = build_process_tree(process_relation)

# # Output parent processes for each leaf process
# for leaf_process in leaf_processes:
#     parents = find_parents(leaf_process)
#     guid_relation.append(parents)

# #print(guid_relation)
# path_output = []
# # guid_relation = output_relationships(process_relation)
# path_id = 0
# for path in guid_relation:
#     #print("Path:")
#     path_output.append([])
#     for guid in path:
#         if guid in process_image_names:
#             #print(process_image_names[guid],guid)
#             path_output[path_id].append((process_image_names[guid],guid))
#         else:
#             #print("Unknown",guid)
#             path_output[path_id].append(("Unknown",guid))
#     path_id += 1
#     #print()
# #print(path_output)
# #print(guid_relation)



# # for path in path_output:
# #     print(path)
# # 定义JSON文件路径
# #file_path = 'path_host1.json'



# path_id = 0
# path_id_dict = {}
# for guid_path in guid_relation:
#     #print("Path:")
#     #path_output.append([])
#     path_id_dict[path_id] = guid_path
#     path_id += 1
#     #print()


# # # 使用 dump() 方法将列表写入JSON文件
# # with open(file_path, 'w') as f:
# #     json.dump(path_output, f)

# # print("List has been saved to", file_path)

# # Query for a specific GUID
# #query = input("Guid:")
# def get_key_from_value(dictionary, value):
#     for key, val in dictionary.items():
#         if val == value:
#             return key
#     return None


# seen =[]

# detection_path = {}
# for query in detection:
#     detection_path[query] = []
#     print("Process Sequence for:", query)
#     for path in guid_relation:
#         #print(path)
#         path_id = get_key_from_value(path_id_dict, path)
#         if query in path or "{"+query+"}" in path and path_id not in seen :#and query not in detection_path
#             for guid in path:
#                 if guid in process_image_names:
#                     file_path = process_image_names[guid]
#                     filename = file_path.split('\\')[-1]
#                     print(filename)
#                     #print(process_image_names[guid],guid)
#                     detection_path[query].append((process_image_names[guid],guid,path_id))
#                 else:
#                     print("Unknown",guid)
#                     detection_path[query].append(("Unknown",guid,path_id))
#             seen.append(path_id)
#        # elif query in detection_path:

#     print()
# print(detection_path)
# max_len ={}
# print("=======================================")
# #print(detection_path)
# for index, (key, value) in enumerate(detection_path.items()):
#     #print(index, key, value)
#     #print(len(value),value)
#     last = value[0][0]
#     tmp  = 1
    
#     if last == "Unknown":#or last is None
#         #last = value[-1][1]
#         #print("!!!!!")
#         if len(value) > tmp:
#             last = value[0 + tmp]
#             #print(last)
#     if last in max_len:
#         if len(value) > max_len[last][0]:
#             max_len[last] = [len(value),key]
#     else:
#         max_len[last] = [len(value),key]

            
# #print(max_len)
        
    
# query_list = []
# for key, value in max_len.items():
#     query_list.append(value[1])
# #print(query_list)
# process_seq = {}
# for query in query_list:
#     process_seq[query] = []
#     print("Process Sequence for:", query)
#     for path in guid_relation:
#         #print(path)
#         #path_id = get_key_from_value(path_id_dict, path)
#         if query in path or "{"+query+"}" in path: #and path_id not in seen:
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


#     #break

# # for path in detection_path:
# #     print(path)


#print(seen)
print("==================process_seq========")
#print(process_seq) 

#file_path = 'path_normal.json'#path_host1.json

# 使用 dump() 方法将列表写入JSON文件
#with open(file_path, 'w') as f:
#    json.dump(process_seq, f)#path_output

with open('path_host1.json') as f:
   process_seq = json.load(f)
with open("image_process_name_host1.json") as f:
   process_image_names = json.load(f)



from collections import defaultdict

def longest_common_subsequence_with_symbols(sequences, symbols):
    # 存儲每個子序列出現在的序列數量
    subsequence_count = defaultdict(int)
    subsequence_length = defaultdict(int)

    # 遍歷每個序列，先根據符號分割，再生成子序列
    for seq in sequences:
        # 根據 symbol list 中的符號分割序列
        split_sequences = split_by_symbols(seq, symbols)
        
        # 針對每個子序列（分割後的片段），生成所有可能的連續子序列
        for subseq in split_sequences:
            seq_len = len(subseq)
            for i in range(seq_len):
                for j in range(i + 2, seq_len + 1):  # 確保子序列長度至少為2
                    subsequence = tuple(subseq[i:j])
                    subsequence_count[subsequence] += 1
                    subsequence_length[subsequence] = len(subsequence)

    # 找到最多序列擁有的最長連續子序列
    max_sequences = 0
    longest_subsequence = []

    for subsequence, count in subsequence_count.items():
        if count > max_sequences or (count == max_sequences and subsequence_length[subsequence] > len(longest_subsequence)):
            max_sequences = count
            longest_subsequence = list(subsequence)

    return longest_subsequence

# 輔助函數：根據符號分割序列
def split_by_symbols(sequence, symbols):
    split_seq = []
    current_subseq = []

    for item in sequence:
        if item in symbols:
            if current_subseq:
                split_seq.append(current_subseq)
                current_subseq = []
        else:
            current_subseq.append(item)
    
    if current_subseq:
        split_seq.append(current_subseq)

    return split_seq


def replace_subsequence(sequences, subsequence, label):
    new_sequences = []
    for seq in sequences:
        new_seq = []
        i = 0
        while i < len(seq):
            if seq[i:i+len(subsequence)] == subsequence:
                new_seq.append(label)
                i += len(subsequence)
            else:
                new_seq.append(seq[i])
                i += 1
        new_sequences.append(new_seq)
    return new_sequences

# 執行子序列替換直到無法再找到公共子序列
def replace_all_common_subsequences(sequences):
    symbol = {}
    symbols = []
    label_counter = ord('A')  # 標記起始
    #while True:
    while has_duplicate_subsequence(sequences,symbols):
        common_subseq = longest_common_subsequence_with_symbols(sequences,symbols)
        print(common_subseq)
        if not common_subseq:
            break
        symbol[chr(label_counter)] = common_subseq
        sequences = replace_subsequence(sequences, common_subseq, chr(label_counter))
        symbols.append(chr(label_counter))
        label_counter += 1
    return sequences,symbol
def get_contiguous_subsequences(sequence, symbols):
    """
    Generate all contiguous subsequences from a given sequence, breaking the sequence 
    when encountering any symbol from the symbol list.
    """
    subsequences = set()
    current_subsequence = []
    
    for element in sequence:
        if element in symbols:  # If the element is in the symbol list, reset the current subsequence
            if current_subsequence:
                for i in range(len(current_subsequence)):
                    for j in range(i+1, len(current_subsequence)+1):
                        subsequences.add(tuple(current_subsequence[i:j]))
                current_subsequence = []
        else:
            current_subsequence.append(element)
    
    # Handle the remaining subsequence at the end
    if current_subsequence:
        for i in range(len(current_subsequence)):
            for j in range(i+1, len(current_subsequence)+1):
                subsequences.add(tuple(current_subsequence[i:j]))

    return subsequences


def has_duplicate_subsequence(sequences, symbols, min_length=2):
    """
    Check if any contiguous subsequence of length >= min_length is repeated across sequences,
    while breaking the sequence when encountering symbols.
    """
    subsequence_count = {}  # Dictionary to count each subsequence

    for sequence in sequences:
        current_subsequences = get_contiguous_subsequences(sequence, symbols)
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
def expand_sequence(sequence, mapping, value_mapping):
    """
    Expands elements in a sequence based on a given mapping dictionary.
    If an element exists in the mapping, it is replaced by the corresponding values in parentheses.
    Additionally, elements can be replaced by values from value_mapping if present.
    """
    expanded = []
    
    for element in sequence:
        # Replace element with mapped values if present
        if element in mapping:
            # Expand mapped elements and apply value_mapping to the inner elements
            expanded_subsequence = [value_mapping.get(e, e) for e in mapping[element]]
            expanded.append(f"({' -> '.join(expanded_subsequence)})")
        # Replace element with value from value_mapping if present
        elif element in value_mapping:
            expanded.append(value_mapping[element])
        else:
            expanded.append(element)  # Add the element as is
    
    return ' -> '.join(expanded)

def format_sequences(sequences, mapping, value_mapping):
    """
    Formats a list of sequences according to the specified format.
    Each sequence is expanded using the provided mapping dictionary and value mapping.
    """
    formatted_sequences = []
    
    for sequence in sequences:
        formatted_sequences.append(expand_sequence(sequence, mapping, value_mapping))
        
    
    return '\n\n'.join(formatted_sequences)


sequences = []

for index,(key,value) in enumerate(process_seq.items()):
    sequences.append([])
    for i in value[::-1]:
        if i[0] != "Unknown":
            sequences[index].append(i[0])
    sequences[index].reverse()

#print("==================sequences========")        
#print(sequences)


s,symbol = replace_all_common_subsequences(sequences)


#print(s)
#print(symbol)

output = format_sequences(s,symbol,process_image_names)
print("===========================================")
print(output)

    #for i in seq[1]:
    #    sequences[key].append(i[1])
# print("==================sequences========")
# unique_prefixes = find_unique_prefixes(sequences)
# print(unique_prefixes)
#print(sequences)

# for i in sequences:
#     i = i[::-1]
"""
original = sequences

# Find unique prefixes
while has_duplicate_subsequence(sequences):
    print("Before:", sequences)
    sequences = find_unique_prefixes(sequences)
    print("After:", sequences)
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


# 使用 dump() 方法将列表写入JSON文件
#with open("final_path_normal.json", 'w') as f:
#    json.dump(final_path, f)#path_output
# 使用 dump() 方法将列表写入JSON文件

print("====================")

for key,value in final_path.items():
    print(key)
    for i in value:
        if type(i) == list:
            for j in i:
                print("<sub>")
                for k in j:
                    if k in process_image_names:
                        print(process_image_names[k],k)
                    else:
                        print("Unknown",j)
                print("</sub>")
                
        else:
            if i in process_image_names:
                print(process_image_names[i],i)
            else:
                print("Unknown",i)
        print()
    




#with open("image_process_name_DC.json", 'w') as f:
#    json.dump(process_image_names, f)#path_output
#print("List has been saved to", file_path)
"""