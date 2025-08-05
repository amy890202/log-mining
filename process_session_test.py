def quicksort(logs, key):
    if len(logs) <= 1:
        return logs
    pivot = logs[len(logs) // 2]
    left = [x for x in logs if key(x) < key(pivot)]
    middle = [x for x in logs if key(x) == key(pivot)]
    right = [x for x in logs if key(x) > key(pivot)]
    return quicksort(left, key) + middle + quicksort(right, key)

def bucket_sort(logs, key, num_buckets):
    if not logs:
        return logs
    min_value, max_value = key(logs[0]), key(logs[0])
    for log in logs:
        value = key(log)
        min_value = min(min_value, value)
        max_value = max(max_value, value)

    range_size = (max_value - min_value) / num_buckets
    buckets = [[] for _ in range(num_buckets)]

    for log in logs:
        index = int((key(log) - min_value) / range_size)
        if index == num_buckets:
            index -= 1
        buckets[index].append(log)

    sorted_logs = []
    for bucket in buckets:
        sorted_logs.extend(sorted(bucket, key=key))
    return sorted_logs

def process_attack_paths(attack_paths,log_DB, sort_algo, num_buckets=10):
    attack_related_event = []
    for process_log in attack_paths:
        target_process_guid = process_log['process_guid']
        sorted_paths = []
        for log in log_DB:
            if log['process_guid'] == target_process_guid:
                sorted_paths.append(log)     
        sorted_events = quicksort(sorted_paths)
        attack_related_event.append(sorted_events)
    return attack_related_event



        
        if sort_algo == 'quicksort':
            sorted_events = quicksort(filtered_events, key=lambda x: x['time_created'])
        elif sort_algo == 'bucketsort':
            sorted_events = bucket_sort(filtered_events, key=lambda x: x['time_created'], num_buckets=num_buckets)
        sorted_paths.append(sorted_events)
    return sorted_paths

# Example usage:
attack_paths = [
    [{'process_guid': '1234', 'time_created': 5}, {'process_guid': '1234', 'time_created': 3}, {'process_guid': '5678', 'time_created': 7}],
    [{'process_guid': '5678', 'time_created': 1}, {'process_guid': '5678', 'time_created': 9}, {'process_guid': '1234', 'time_created': 4}]
]
sorted_paths_quick = process_attack_paths(attack_paths, 'quicksort')
sorted_paths_bucket = process_attack_paths(attack_paths, 'bucketsort')
print(sorted_paths_quick)
print(sorted_paths_bucket)
