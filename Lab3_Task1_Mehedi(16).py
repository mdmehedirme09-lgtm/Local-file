book_ids = [258, 102, 395, 175, 330, 118, 410,240,
             149, 315, 189, 360, 135, 274,
            201, 348, 160, 290, 225, 379]

comparisons = 0
swaps = 0
check_ascending = True

for i in range(len(book_ids) - 1):
    if book_ids[i] > book_ids[i + 1]:
        check_ascending = False
        break

if check_ascending:
    print("Catalog is already sorted.")

else:
    for i in range (len(book_ids)-1):
        min_index=i
        for j in range(i+1,len(book_ids)):
            if book_ids[j]<book_ids[min_index]:
                min_index=j
        book_ids[i],book_ids[min_index]=book_ids[min_index],book_ids[i]
        if min_index != i:
            book_ids[i], book_ids[min_index] = book_ids[min_index], book_ids[i]
            swaps += 1

    print("Sorted Book IDs:")
    print(book_ids)
    print("Number of comparisons:", comparisons)
    print("Number of swaps:", swaps)


search_id = int(input("Enter Book ID to search: "))
found = False

for i in range(len(book_ids)):
    if book_ids[i] == search_id:
        found = True
        break

if found:
    print("Book is available in the catalog.")
else:
    print("Book is not available in the catalog.")
