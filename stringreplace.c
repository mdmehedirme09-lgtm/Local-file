#include <stdio.h>
#include <string.h>

int main() {
    char text[500], find[50], replace[50], result[1000];
    char *pos;
    int index = 0;

    printf("Enter a text:\n");
    fgets(text, sizeof(text), stdin);

    // Remove trailing newline if exists
    text[strcspn(text, "\n")] = '\0';

    printf("Enter the word to find: ");
    scanf("%s", find);

    printf("Enter the word to replace with: ");
    scanf("%s", replace);

    result[0] = '\0'; // initialize result string as empty

    // Search and replace all occurrences
    char *current = text;
    while ((pos = strstr(current, find)) != NULL) {
        // Copy part before the found word
        strncat(result, current, pos - current);

        // Add replacement word
        strcat(result, replace);

        // Move pointer past the found word
        current = pos + strlen(find);
    }

    // Copy the remaining part of the text
    strcat(result, current);

    printf("\nUpdated text:\n%s\n", result);

    return 0;
}

