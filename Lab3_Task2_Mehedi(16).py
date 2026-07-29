book_ids = [102, 118, 135, 149, 160, 175, 189, 201, 225, 240,
            258, 274, 290, 315, 330, 348, 360, 379, 395, 410]

target = int(input("Enter Book ID to search: "))
low = 0
high = len(book_ids) - 1
comparisons = 0
found = False

while low <= high:
    comparisons += 1
    mid = (low + high) // 2
    if book_ids[mid] == target:
        print("Book found at index:", mid)
        print("Number of comparisons:", comparisons)
        found = True
        break
    elif target < book_ids[mid]:
        high = mid - 1
    else:
        low = mid + 1

if not found:
    print("Book is not available")
    print("Number of comparisons:", comparisons)
    if high >= 0:
        print("Closest smaller Book ID:", book_ids[high])
    else:
        print("No smaller Book ID available")

    if low < len(book_ids):
        print("Closest larger Book ID:", book_ids[low])
    else:
        print("No larger Book ID available")