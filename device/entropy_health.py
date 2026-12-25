# RCT, we check every byte of the data to ensure that there
# are no sequences of repeated bytes that exceed a certain threshold. 
#This is important for cryptographic applications where patterns in 
#the data can lead to vulnerabilities. The function returns True if the data
# passes the repetition count test, and False if it fails.
def repetition_count_test(data: bytes, cutoff: int = 5) -> bool:

    if not data:
        raise ValueError("Data must not be empty")

    count = 1

    for i in range(1, len(data)):

        if data[i] == data[i - 1]:
            count += 1
        else:
            count = 1

        if count >= cutoff:
            return False

    return True
# APT
def adaptive_proportion_test(
    data: bytes,
    window_size: int = 8,
    cutoff: int = 6
) -> bool:

    if len(data) != window_size:
        raise ValueError("Invalid window size")

    if not 1 <= cutoff <= window_size:
        raise ValueError("Invalid cutoff")

    reference = data[0]

    count = 0

    for sample in data:

        if sample == reference:
            count += 1

    return count < cutoff