// ======================================================================
// ALL 10 PROGRAMS – COMPLETE LONG SHEET (Program 1 to Program 10)
// ======================================================================

// Program 1: Stack using Array (Menu Driven)
#include <stdio.h>
#define MAX 5
int stack[MAX];
int top = -1;

void push() {
    int item;
    if (top == MAX - 1) {
        printf("Stack Overflow! Cannot push.\n");
    } else {
        printf("Enter element to push: ");
        scanf("%d", &item);
        top++;
        stack[top] = item;
        printf("%d pushed successfully.\n", item);
    }
}

void pop() {
    if (top == -1) {
        printf("Stack Underflow! Nothing to pop.\n");
    } else {
        printf("Popped element: %d\n", stack[top]);
        top--;
    }
}

void display() {
    if (top == -1) {
        printf("Stack is empty.\n");
    } else {
        printf("Stack elements (from top): ");
        for (int i = top; i >= 0; i--) {
            printf("%d ", stack[i]);
        }
        printf("\n");
    }
}

int main() {
    int choice;
    do {
        printf("\n--- Stack Operations ---\n");
        printf("1. Push\n2. Pop\n3. Display\n4. Exit\n");
        printf("Enter choice: ");
        scanf("%d", &choice);
        switch (choice) {
            case 1: push(); break;
            case 2: pop(); break;
            case 3: display(); break;
            case 4: printf("Exiting program...\n"); break;
            default: printf("Invalid choice!\n");
        }
    } while (choice != 4);
    return 0;
}

// ======================================================================

// Program 2: Infix to Postfix Conversion
#include <stdio.h>
#include <ctype.h>

char stack[100];
int top = -1;
char infix[100], postfix[100];

void push(char c) {
    stack[++top] = c;
}

char pop() {
    return stack[top--];
}

int precedence(char op) {
    if (op == '+' || op == '-') return 1;
    if (op == '*' || op == '/' || op == '%') return 2;
    if (op == '^') return 3;
    return 0;
}

void infixToPostfix() {
    int i = 0, j = 0;
    push('(');  // sentinel
    char ch;
    while ((ch = infix[i++]) != '\0') {
        if (isalnum(ch)) {
            postfix[j++] = ch;
        }
        else if (ch == '(') {
            push(ch);
        }
        else if (ch == ')') {
            while (stack[top] != '(') {
                postfix[j++] = pop();
            }
            pop(); // discard '('
        }
        else { // operator
            while (precedence(stack[top]) >= precedence(ch)) {
                postfix[j++] = pop();
            }
            push(ch);
        }
    }
    while (stack[top] != '(') {
        postfix[j++] = pop();
    }
    postfix[j] = '\0';
}

int main() {
    printf("Enter infix expression: ");
    scanf("%s", infix);
    infixToPostfix();
    printf("Postfix: %s\n", postfix);
    return 0;
}

// ======================================================================

// Program 3: Postfix Expression Evaluation (single digit operands)
#include <stdio.h>
#include <ctype.h>
#include <math.h>

#define MAX 100
int stack[MAX];
int top = -1;

void push(int val) { stack[++top] = val; }
int pop() { return stack[top--]; }

int evaluatePostfix(char *exp) {
    int i, op1, op2, res;
    for (i = 0; exp[i]; i++) {
        if (isdigit(exp[i])) {
            push(exp[i] - '0');
        } else {
            op2 = pop();
            op1 = pop();
            switch (exp[i]) {
                case '+': res = op1 + op2; break;
                case '-': res = op1 - op2; break;
                case '*': res = op1 * op2; break;
                case '/': res = op1 / op2; break;
                case '%': res = op1 % op2; break;
                case '^': res = (int)pow(op1, op2); break;
                default: res = 0;
            }
            push(res);
        }
    }
    return pop();
}

int main() {
    char exp[100];
    printf("Enter postfix expression (single digits): ");
    scanf("%s", exp);
    printf("Result = %d\n", evaluatePostfix(exp));
    return 0;
}

// ======================================================================

// Program 4: Circular Queue using Array
#include <stdio.h>
#define MAX 5
int queue[MAX];
int front = -1, rear = -1;

int isFull() {
    return (front == 0 && rear == MAX-1) || (front == rear + 1);
}

int isEmpty() {
    return front == -1;
}

void enqueue() {
    int val;
    if (isFull()) {
        printf("Circular Queue Overflow!\n");
    } else {
        printf("Enter value: ");
        scanf("%d", &val);
        if (front == -1) front = 0;
        rear = (rear + 1) % MAX;
        queue[rear] = val;
        printf("%d enqueued\n", val);
    }
}

void dequeue() {
    if (isEmpty()) {
        printf("Circular Queue Underflow!\n");
    } else {
        int val = queue[front];
        if (front == rear) front = rear = -1;
        else front = (front + 1) % MAX;
        printf("Dequeued: %d\n", val);
    }
}

void display() {
    if (isEmpty()) {
        printf("Queue is empty\n");
    } else {
        printf("Queue: ");
        int i = front;
        while (1) {
            printf("%d ", queue[i]);
            if (i == rear) break;
            i = (i + 1) % MAX;
        }
        printf("\n");
    }
}

int main() {
    int ch;
    do {
        printf("\n1.Enqueue  2.Dequeue  3.Display  4.Exit\n");
        printf("Choice: ");
        scanf("%d", &ch);
        switch (ch) {
            case 1: enqueue(); break;
            case 2: dequeue(); break;
            case 3: display(); break;
            case 4: printf("Exiting...\n"); break;
            default: printf("Invalid choice\n");
        }
    } while (ch != 4);
    return 0;
}

// ======================================================================

// Program 5: Double Ended Queue (Deque) using Array
#include <stdio.h>
#define MAX 5
int deque[MAX];
int front = -1, rear = -1;

int isFull()  { return (front == 0 && rear == MAX-1) || (front == rear+1); }
int isEmpty() { return front == -1; }

void insertFront() {
    int val;
    if (isFull()) { printf("Deque Full!\n"); return; }
    printf("Enter value: "); scanf("%d", &val);
    if (front == -1) front = rear = 0;
    else if (front == 0) front = MAX-1;
    else front--;
    deque[front] = val;
    printf("%d inserted front\n", val);
}

void insertRear() {
    int val;
    if (isFull()) { printf("Deque Full!\n"); return; }
    printf("Enter value: "); scanf("%d", &val);
    if (front == -1) front = rear = 0;
    else if (rear == MAX-1) rear = 0;
    else rear++;
    deque[rear] = val;
    printf("%d inserted rear\n", val);
}

void deleteFront() {
    if (isEmpty()) { printf("Deque Empty!\n"); return; }
    printf("Deleted front: %d\n", deque[front]);
    if (front == rear) front = rear = -1;
    else if (front == MAX-1) front = 0;
    else front++;
}

void deleteRear() {
    if (isEmpty()) { printf("Deque Empty!\n"); return; }
    printf("Deleted rear: %d\n", deque[rear]);
    if (front == rear) front = rear = -1;
    else if (rear == 0) rear = MAX-1;
    else rear--;
}

void displayDeque() {
    if (isEmpty()) { printf("Deque Empty\n"); return; }
    printf("Deque (front to rear): ");
    int i = front;
    do {
        printf("%d ", deque[i]);
        i = (i + 1) % MAX;
    } while (i != (rear + 1) % MAX);
    printf("\n");
}

int main() {
    int ch;
    do {
        printf("\n1.Insert Front  2.Insert Rear  3.Delete Front  4.Delete Rear  5.Display  6.Exit\n");
        scanf("%d", &ch);
        switch (ch) {
            case 1: insertFront(); break;
            case 2: insertRear(); break;
            case 3: deleteFront(); break;
            case 4: deleteRear(); break;
            case 5: displayDeque(); break;
            case 6: printf("Exiting...\n"); break;
            default: printf("Invalid\n");
        }
    } while (ch != 6);
    return 0;
}

// ======================================================================
// Program 6: Singly Linked List – Student Records
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Student {
    char usn[20];
    char name[50];
    char branch[20];
    int sem;
    char phno[15];
    struct Student *next;
};

struct Student *head = NULL;

struct Student* createNode() {
    struct Student *node = (struct Student*)malloc(sizeof(struct Student));
    printf("USN: "); scanf("%s", node->usn);
    printf("Name: "); scanf(" %[^\n]", node->name);
    printf("Branch: "); scanf("%s", node->branch);
    printf("Semester: "); scanf("%d", &node->sem);
    printf("Phone: "); scanf("%s", node->phno);
    node->next = NULL;
    return node;
}

void insertFront() {
    struct Student *node = createNode();
    node->next = head;
    head = node;
    printf("Inserted at front\n");
}

void insertEnd() {
    struct Student *node = createNode();
    if (!head) head = node;
    else {
        struct Student *temp = head;
        while (temp->next) temp = temp->next;
        temp->next = node;
    }
    printf("Inserted at end\n");
}

void deleteFront() {
    if (!head) { printf("Empty list\n"); return; }
    struct Student *temp = head;
    head = head->next;
    free(temp);
    printf("Deleted front\n");
}

void deleteEnd() {
    if (!head) { printf("Empty list\n"); return; }
    if (!head->next) {
        free(head);
        head = NULL;
        return;
    }
    struct Student *temp = head;
    while (temp->next->next) temp = temp->next;
    free(temp->next);
    temp->next = NULL;
    printf("Deleted end\n");
}

void displayStudents() {
    if (!head) { printf("List empty\n"); return; }
    struct Student *temp = head;
    int cnt = 0;
    printf("\n--- Student Records ---\n");
    while (temp) {
        printf("%d. USN:%s  Name:%s  Branch:%s  Sem:%d  Ph:%s\n",
               ++cnt, temp->usn, temp->name, temp->branch, temp->sem, temp->phno);
        temp = temp->next;
    }
}

int main() {
    int ch;
    do {
        printf("\n1.Insert Front  2.Insert End  3.Delete Front  4.Delete End  5.Display  6.Exit\n");
        scanf("%d", &ch);
        switch (ch) {
            case 1: insertFront(); break;
            case 2: insertEnd(); break;
            case 3: deleteFront(); break;
            case 4: deleteEnd(); break;
            case 5: displayStudents(); break;
            case 6: printf("Exiting...\n"); break;
            default: printf("Invalid\n");
        }
    } while (ch != 6);
    return 0;
}

// ======================================================================






#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Structure for an Employee Node
struct EmployeeNode {
    char ssn[15], name[50], dept[30], designation[30], phno[15];
    float salary;
    struct EmployeeNode *prev;
    struct EmployeeNode *next;
};

struct EmployeeNode *head = NULL;
struct EmployeeNode *tail = NULL;
int nodeCount = 0;

// Function to create a new employee node
struct EmployeeNode* createNode() {
    struct EmployeeNode *newNode = (struct EmployeeNode*)malloc(sizeof(struct EmployeeNode));
    if (newNode == NULL) {
        printf("Memory allocation failed!\n");
        exit(1);
    }
    printf("Enter SSN: ");
    scanf("%s", newNode->ssn);
    printf("Enter Name: ");
    scanf(" %[^\n]", newNode->name);
    printf("Enter Department: ");
    scanf(" %[^\n]", newNode->dept);
    printf("Enter Designation: ");
    scanf(" %[^\n]", newNode->designation);
    printf("Enter Salary: ");
    scanf("%f", &newNode->salary);
    printf("Enter Phone Number: ");
    scanf("%s", newNode->phno);
    newNode->prev = NULL;
    newNode->next = NULL;
    return newNode;
}

// a. Create a DLL of N Employees Data by using end insertion.
void createDLL() {
    int n, i;
    printf("Enter the number of employees to add: ");
    scanf("%d", &n);
    for (i = 0; i < n; i++) {
        printf("\nEnter details for employee %d:\n", i + 1);
        struct EmployeeNode *newNode = createNode();
        if (head == NULL) {
            head = newNode;
            tail = newNode;
        } else {
            tail->next = newNode;
            newNode->prev = tail;
            tail = newNode;
        }
        nodeCount++;
    }
    printf("DLL created with %d employee nodes.\n", n);
}

// b. Display the status of DLL and count the number of nodes in it
void displayDLL() {
    if (head == NULL) {
        printf("Doubly Linked List is empty.\n");
        return;
    }
    struct EmployeeNode *current = head;
    int i = 1;
    printf("\n--- Employee Data in DLL ---\n");
    while (current != NULL) {
        printf("Employee %d:\n", i++);
        printf("  SSN: %s\n", current->ssn);
        printf("  Name: %s\n", current->name);
        printf("  Department: %s\n", current->dept);
        printf("  Designation: %s\n", current->designation);
        printf("  Salary: %.2f\n", current->salary);
        printf("  Phone Number: %s\n", current->phno);
        printf("---------------------------\n");
        current = current->next;
    }
    printf("Total number of nodes in DLL: %d\n", nodeCount);
}

// c. Perform Insertion at End of DLL
void insertAtEnd() {
    struct EmployeeNode *newNode = createNode();
    if (head == NULL) {
        head = newNode;
        tail = newNode;
    } else {
        tail->next = newNode;
        newNode->prev = tail;
        tail = newNode;
    }
    nodeCount++;
    printf("Employee inserted at the end.\n");
}

// c. Perform Deletion at End of DLL
void deleteAtEnd() {
    if (head == NULL) {
        printf("DLL is empty. Cannot delete from end.\n");
        return;
    }
    struct EmployeeNode *temp = tail;
    if (head == tail) { // Only one node
        head = NULL;
        tail = NULL;
    } else {
        tail = tail->prev;
        tail->next = NULL;
    }
    printf("Employee with SSN %s deleted from the end.\n", temp->ssn);
    free(temp);
    nodeCount--;
}

// d. Perform Insertion at Front of DLL
void insertAtFront() {
    struct EmployeeNode *newNode = createNode();
    if (head == NULL) {
        head = newNode;
        tail = newNode;
    } else {
        newNode->next = head;
        head->prev = newNode;
        head = newNode;
    }
    nodeCount++;
    printf("Employee inserted at the front.\n");
}

// d. Perform Deletion at Front of DLL
void deleteAtFront() {
    if (head == NULL) {
        printf("DLL is empty. Cannot delete from front.\n");
        return;
    }
    struct EmployeeNode *temp = head;
    if (head == tail) { // Only one node
        head = NULL;
        tail = NULL;
    } else {
        head = head->next;
        head->prev = NULL;
    }
    printf("Employee with SSN %s deleted from the front.\n", temp->ssn);
    free(temp);
    nodeCount--;
}

// e. Demonstrate how this DLL can be used as Double Ended Queue
void demonstrateDeque() {
    printf("\n--- Demonstrating DLL as a Double Ended Queue (Deque) ---\n");
    printf("1. Enqueue (Insert) at Front\n");
    insertAtFront();
    displayDLL();

    printf("\n2. Enqueue (Insert) at Rear (End)\n");
    insertAtEnd();
    displayDLL();

    printf("\n3. Dequeue (Delete) from Front\n");
    deleteAtFront();
    displayDLL();

    printf("\n4. Dequeue (Delete) from Rear (End)\n");
    deleteAtEnd();
    displayDLL();
}

int main() {
    int choice;
    do {
        printf("\n--- Doubly Linked List Operations Menu ---\n");
        printf("1. Create DLL (End Insertion)\n");
        printf("2. Display DLL Status and Count Nodes\n");
        printf("3. Insert at End\n");
        printf("4. Delete at End\n");
        printf("5. Insert at Front\n");
        printf("6. Delete at Front\n");
        printf("7. Demonstrate as Double Ended Queue\n");
        printf("8. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1: createDLL(); break;
            case 2: displayDLL(); break;
            case 3: insertAtEnd(); break;
            case 4: deleteAtEnd(); break;
            case 5: insertAtFront(); break;
            case 6: deleteAtFront(); break;
            case 7: demonstrateDeque(); break;
            case 8: printf("Exiting program.\n"); break;
            default: printf("Invalid choice. Please try again.\n");
        }
    } while (choice != 8);

    // Free remaining memory before exiting
    struct EmployeeNode *current = head;
    while (current != NULL) {
        struct EmployeeNode *temp = current;
        current = current->next;
        free(temp);
    }
    return 0;
}







//---------------------------88888888888888888888888888888------------------------

#include <stdio.h>
#include <stdlib.h>

// Structure for a BST node
struct Node {
    int data;
    struct Node *left;
    struct Node *right;
};

// Function to create a new node
struct Node* createNode(int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    if (newNode == NULL) {
        printf("Memory allocation failed!\n");
        exit(1);
    }
    newNode->data = data;
    newNode->left = NULL;
    newNode->right = NULL;
    return newNode;
}

// Function to insert a node into the BST
struct Node* insert(struct Node* root, int data) {
    if (root == NULL) {
        return createNode(data);
    }
    if (data < root->data) {
        root->left = insert(root->left, data);
    } else if (data > root->data) {
        root->right = insert(root->right, data);
    }
    return root;
}

// Function for Inorder traversal
void inorderTraversal(struct Node* root) {
    if (root != NULL) {
        inorderTraversal(root->left);
        printf("%d ", root->data);
        inorderTraversal(root->right);
    }
}

// Function for Preorder traversal
void preorderTraversal(struct Node* root) {
    if (root != NULL) {
        printf("%d ", root->data);
        preorderTraversal(root->left);
        preorderTraversal(root->right);
    }
}

// Function for Postorder traversal
void postorderTraversal(struct Node* root) {
    if (root != NULL) {
        postorderTraversal(root->left);
        postorderTraversal(root->right);
        printf("%d ", root->data);
    }
}

// Function to search for an element in the BST
struct Node* search(struct Node* root, int key) {
    if (root == NULL || root->data == key) {
        return root;
    }
    if (key < root->data) {
        return search(root->left, key);
    } else {
        return search(root->right, key);
    }
}

int main() {
    struct Node* root = NULL;
    int choice, key;
    int initial_elements[] = {6, 9, 5, 2, 8, 15, 24, 14, 7, 8, 5, 2};
    int num_initial_elements = sizeof(initial_elements) / sizeof(initial_elements[0]);

    do {
        printf("\n--- Binary Search Tree Operations ---\n");
        printf("1. Create BST with initial elements\n");
        printf("2. Traverse BST (Inorder, Preorder, Postorder)\n");
        printf("3. Search for an element\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                root = NULL;
                for (int i = 0; i < num_initial_elements; i++) {
                    root = insert(root, initial_elements[i]);
                }
                printf("BST created with initial elements.\n");
                break;
            case 2:
                if (root == NULL) {
                    printf("BST is empty. Create first.\n");
                } else {
                    printf("Inorder:   "); inorderTraversal(root);   printf("\n");
                    printf("Preorder:  "); preorderTraversal(root);  printf("\n");
                    printf("Postorder: "); postorderTraversal(root); printf("\n");
                }
                break;
            case 3:
                if (root == NULL) {
                    printf("BST is empty. Create first.\n");
                } else {
                    printf("Enter element to search: ");
                    scanf("%d", &key);
                    if (search(root, key) != NULL) {
                        printf("%d found in BST.\n", key);
                    } else {
                        printf("%d not found.\n", key);
                    }
                }
                break;
            case 4:
                printf("Exiting...\n");
                break;
            default:
                printf("Invalid choice.\n");
        }
    } while (choice != 4);

    return 0;
}



//---------------------------999999999999999999999999-----------------------

#include <stdio.h>
#include <stdlib.h>

#define MAX_CITIES 20

int adjMatrix[MAX_CITIES][MAX_CITIES];
int visited[MAX_CITIES];
int numCities;

// Create graph using Adjacency Matrix
void createGraph() {
    int i, j;
    printf("Enter number of cities (max %d): ", MAX_CITIES);
    scanf("%d", &numCities);

    if (numCities > MAX_CITIES || numCities <= 0) {
        printf("Invalid number.\n");
        exit(0);
    }

    printf("Enter adjacency matrix (1 = directed edge, 0 = no edge):\n");
    for (i = 0; i < numCities; i++) {
        for (j = 0; j < numCities; j++) {
            scanf("%d", &adjMatrix[i][j]);
        }
    }
}

// DFS to print reachable nodes
void dfs(int startNode) {
    visited[startNode] = 1;
    printf("%d ", startNode);

    for (int j = 0; j < numCities; j++) {
        if (adjMatrix[startNode][j] == 1 && !visited[j]) {
            dfs(j);
        }
    }
}

int main() {
    int startNode, i;

    createGraph();

    printf("\nEnter starting node (0 to %d): ", numCities - 1);
    scanf("%d", &startNode);

    if (startNode < 0 || startNode >= numCities) {
        printf("Invalid starting node.\n");
        return 1;
    }

    for (i = 0; i < numCities; i++) visited[i] = 0;

    printf("Reachable nodes from %d using DFS: ", startNode);
    dfs(startNode);
    printf("\n");

    return 0;
}





//-------------------------1000000000000000000000000000000----------------------


#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int key;          // 4-digit key
    char name[50];
} Employee;

Employee *hashTable[100];
int tableSize;

int fnCompHash(int k) {
    return k % tableSize;
}

void fnInsRecord(Employee *emp) {
    int index = fnCompHash(emp->key);
    while (hashTable[index] != NULL) {
        printf("Collision at %d → probing...\n", index);
        index = (index + 1) % tableSize;
        if (index == fnCompHash(emp->key)) {
            printf("Hash table full!\n");
            return;
        }
    }
    hashTable[index] = emp;
}

Employee *fnSrchRecord(int searchKey) {
    int index = fnCompHash(searchKey);
    int start = index;
    while (hashTable[index] != NULL) {
        if (hashTable[index]->key == searchKey) {
            return hashTable[index];
        }
        index = (index + 1) % tableSize;
        if (index == start) break;
    }
    return NULL;
}

void displayHashTable() {
    printf("\n--- Hash Table ---\n");
    for (int i = 0; i < tableSize; i++) {
        printf("Index %2d: ", i);
        if (hashTable[i]) {
            printf("Key: %d, Name: %s\n", hashTable[i]->key, hashTable[i]->name);
        } else {
            printf("Empty\n");
        }
    }
}

int main() {
    int n;
    printf("Enter number of records (N): ");
    scanf("%d", &n);

    printf("Enter hash table size (m): ");
    scanf("%d", &tableSize);

    for (int i = 0; i < tableSize; i++) hashTable[i] = NULL;

    printf("\nEnter %d records (4-digit key + name):\n", n);
    for (int i = 0; i < n; i++) {
        Employee *emp = malloc(sizeof(Employee));
        printf("Record %d → Key Name: ", i+1);
        scanf("%d %s", &emp->key, emp->name);
        fnInsRecord(emp);
    }

    displayHashTable();

    int sk;
    printf("\nEnter key to search: ");
    scanf("%d", &sk);
    Employee *found = fnSrchRecord(sk);
    if (found) {
        printf("Found → Key: %d, Name: %s\n", found->key, found->name);
    } else {
        printf("Key %d not found.\n", sk);
    }

    return 0;
}
