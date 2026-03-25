#include <stdio.h>

int main() {
    char name[100];
    int choice;
    int a, b;
    printf("Welcome to DevOps C App\n");
    printf("Enter your name: ");
    scanf("%99s", name);
    printf("Hello, %s!\n", name);

    printf("\nMenu:\n1. Greet User\n2. Add Two Numbers\n");
    printf("Enter your choice: ");
    scanf("%d", &choice);

    if (choice == 1) {
        printf("Hello again, %s!\n", name);
    } else if (choice == 2) {
        printf("Enter two numbers to add: ");
        scanf("%d %d", &a, &b);
        printf("Sum: %d\n", a + b);
    } else {
        printf("Invalid choice!\n");
    }

    return 0;
}
