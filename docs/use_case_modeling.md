
# QuickBite - Use Case Modeling

## 1. System Overview

QuickBite is a university cafeteria pre-ordering system that allows students to browse meals, place orders, and track their order status. Staff members can manage meals and process student orders.

## 2. Actors

### Primary Actors

- **Student:** Logs in, browses meals, places orders, views order status, and cancels orders.
- **Staff:** Manages menu items, views incoming orders, updates order status, and views order summaries.

### Supporting Actor

- **System:** Validates user information, processes orders, and updates order information.

## 3. Use Case List

| ID | Use Case | Actor |
|---|---|---|
| UC-01 | Login | Student / Staff |
| UC-02 | Browse and Search Meals | Student |
| UC-03 | Place Order | Student |
| UC-04 | Cancel Order | Student |
| UC-05 | View Order Status | Student |
| UC-06 | Manage Menu | Staff |
| UC-07 | View and Update Orders | Staff |
| UC-08 | View Order Summary | Staff |

## 4. Use Case Descriptions

### UC-01: Login

**Actor:** Student / Staff

**Precondition:** The user has an existing account.

**Main Flow:**
1. The user opens the login page.
2. The user enters their username and password.
3. The system validates the credentials.
4. The system identifies the user's role.
5. The system redirects the user to the appropriate dashboard.

**Alternative Flow:**
- If the credentials are incorrect, the system displays an error message.

**Postcondition:** The user successfully accesses the system.

### UC-02: Browse and Search Meals

**Actor:** Student

**Precondition:** The student is logged in.

**Main Flow:**
1. The student opens the menu page.
2. The system displays available meals.
3. The student browses the menu.
4. The student can search for a specific meal.
5. The system displays matching results.

**Postcondition:** The student can view available meals.

### UC-03: Place Order

**Actor:** Student

**Precondition:** The student is logged in and meals are available.

**Main Flow:**
1. The student selects a meal.
2. The student chooses the quantity.
3. The student selects a pickup time.
4. The system calculates the total amount.
5. The student confirms the order.
6. The system saves the order.
7. The order receives a Pending status.

**Postcondition:** A new order is created successfully.

### UC-04: Cancel Order

**Actor:** Student

**Precondition:** The student has an order that can still be cancelled.

**Main Flow:**
1. The student opens their orders page.
2. The student selects an order.
3. The student requests cancellation.
4. The system checks whether cancellation is allowed.
5. The system updates the order status.

**Alternative Flow:**
- If the order cannot be cancelled, the system displays an appropriate message.

**Postcondition:** The order is cancelled when cancellation is permitted.

### UC-05: View Order Status

**Actor:** Student

**Precondition:** The student has placed an order.

**Main Flow:**
1. The student opens the orders page.
2. The system displays the student's orders.
3. The student selects an order.
4. The system displays its current status.

**Postcondition:** The student can track the order.

### UC-06: Manage Menu

**Actor:** Staff

**Precondition:** Staff is logged in.

**Main Flow:**
1. Staff opens the menu management page.
2. Staff can add a new meal.
3. Staff can edit existing meal information.
4. Staff can delete a meal.
5. Staff can update meal availability.
6. The system saves the changes.

**Postcondition:** The menu is updated.

### UC-07: View and Update Orders

**Actor:** Staff

**Precondition:** Staff is logged in.

**Main Flow:**
1. Staff opens the orders dashboard.
2. The system displays incoming orders.
3. Staff selects an order.
4. Staff updates its status.
5. The system saves the new status.

**Order Status Flow:**
- Pending
- Preparing
- Ready
- Completed

**Postcondition:** The order information and status are updated.

### UC-08: View Order Summary

**Actor:** Staff

**Precondition:** Staff is logged in.

**Main Flow:**
1. Staff opens the summary page.
2. The system retrieves order information.
3. The system displays the available order summary.

**Postcondition:** Staff can review order information.

## 5. Requirements Traceability

| Functional Requirement | Related Use Case |
|---|---|
| FR-01: User Authentication and Role Management | UC-01 |
| FR-02: Browse and Search Meals | UC-02 |
| FR-03: Create and Manage Orders | UC-03, UC-04, UC-05 |
| FR-04: Menu Management | UC-06 |
| FR-05: Order Processing and Status Management | UC-07 |
| FR-06: View Order Summary | UC-08 |

## 6. Conclusion

The use case model describes how students and staff interact with the QuickBite system. It identifies the main system functions and clarifies the responsibilities of each actor.
