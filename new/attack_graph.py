import json
import os

print("==================process_seq========")
#print(process_seq) 

#file_path = 'path_normal.json'#path_host1.json

# 使用 dump() 方法将列表写入JSON文件
#with open(file_path, 'w') as f:
#    json.dump(process_seq, f)#path_output

with open('path_exchange1.json') as f:
   process_seq = json.load(f)
with open("image_process_name_exchange1.json") as f:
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
    #print(value_mapping)
    #print(mapping)
    for element in sequence:
        # Replace element with mapped values if present
        #print(value_mapping[element])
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

