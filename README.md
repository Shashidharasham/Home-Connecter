# HomeConnect – Every Home Service, One App

### Full-Stack On-Demand Home Services Marketplace

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-Local_Prototype-success?style=for-the-badge)

---

## Project Overview

HomeConnect is a responsive full-stack web application designed to connect customers with nearby professional home service providers through a unified digital marketplace. The platform simplifies the process of discovering, booking, managing and tracking home maintenance and repair services.

The application integrates customer service booking, location-based worker discovery, transactional job assignment, automated commission calculations, milestone-based membership management, customer reviews and administrative operations into a single platform.

HomeConnect provides three dedicated interfaces: Customer Portal, Worker Dashboard and Admin Control Center. Each interface is designed to address the specific requirements of its respective users while maintaining synchronized operations through a centralized SQLite database.

The project is developed using Python, HTML, CSS, JavaScript and SQLite, demonstrating practical knowledge of full-stack web development, database management, business process automation and software architecture.

---

## Table of Contents

- Project Overview
- Business Objectives
- Key Features
- Service Categories
- Technology Stack
- System Architecture
- Customer Portal
- Worker Dashboard
- Admin Control Center
- Nearby Worker Discovery
- Atomic Booking Assignment
- Booking Lifecycle
- Commission and Revenue Model
- Membership Management
- Database Architecture
- API Reference
- Project Structure
- Installation and Execution
- Testing and Verification
- Business Benefits
- Skills Demonstrated
- Future Enhancements
- Project Limitations
- Conclusion

---

## Business Objectives

The primary objective of HomeConnect is to establish an efficient digital marketplace that simplifies access to professional home services while providing reliable operational and financial management.

- Simplify home service discovery and booking.
- Connect customers with eligible nearby professionals.
- Improve service accessibility and customer convenience.
- Prevent duplicate job assignments.
- Automate commission and worker payout calculations.
- Monitor worker performance and availability.
- Improve transparency in service pricing.
- Manage membership-based revenue generation.
- Provide centralized administrative monitoring.
- Demonstrate scalable marketplace business logic.

---

## Key Features

| Feature | Description |
|---|---|
| Service Marketplace | 31 home services across 8 categories |
| Worker Discovery | Location-based matching using the Haversine algorithm |
| Service Booking | Immediate and scheduled booking information |
| Live Job Tracking | Polling-based booking status synchronization |
| Atomic Assignment | First-accept-wins booking mechanism |
| Request Countdown | Configurable 30-second request expiry |
| Financial Settlement | Automated commission and payout calculation |
| Membership Management | Milestone-based membership renewal |
| Customer Feedback | Rating and review management |
| Admin Dashboard | Centralized operational and financial monitoring |
| Support System | Customer and worker support tickets |
| Multi-Device Simulator | Interactive customer, worker and admin simulation |
| Responsive Design | Desktop and mobile-friendly interface |

---

## Service Categories

HomeConnect provides a comprehensive range of 31 home services distributed across eight major categories.

| Category | Available Services |
|---|---|
| Plumbing | Tap Repair, Pipe Leakage, Drain Cleaning, Toilet Repair, Water Tank Repair |
| Electrical | Switch Repair, Fan Installation, Wiring Repair, Light Installation |
| Carpentry | Door Repair, Furniture Assembly, Lock Repair, Cabinet Repair |
| Home Appliances | AC Service, Fridge Repair, Washing Machine Repair, Microwave Repair |
| Cleaning | Home Cleaning, Bathroom Cleaning, Kitchen Cleaning, Sofa Cleaning |
| Painting | Wall Painting, Touch Up, Exterior Painting |
| Construction | Masonry, Tile Repair, Waterproofing, Renovation |
| Other Services | Handyman, Pest Control, Gardening |

**Total Service Categories: 8**

**Total Available Services: 31**

---

## Technology Stack

| Technology | Implementation |
|---|---|
| Python | Backend development and business logic |
| HTML5 | Website structure and page development |
| CSS3 | Responsive design, styling and animations |
| JavaScript | Dynamic interaction and API integration |
| SQLite | Database storage and management |
| JSON | Frontend and backend data exchange |
| HTTP API | Client-server communication |
| Haversine Algorithm | Geographic distance calculation |
| SQLite Transactions | Atomic booking and financial settlement |
| Visual Studio Code | Development environment |
| GitHub | Source code management and documentation |

The application uses Python's standard libraries, including:

- http.server
- sqlite3
- json
- math
- pathlib

No additional third-party Python packages or external API keys are required for the core application.

---

## System Architecture

HomeConnect follows a client-server architecture that separates the presentation layer, business logic and database operations.

```mermaid
flowchart TD
    A[Customer Portal] --> D[Frontend Interface]
    B[Worker Dashboard] --> D
    C[Admin Control Center] --> D
    T[Section 40 Simulator] --> D
    D --> E[HTML CSS JavaScript]
    E --> F[HTTP API]
    F --> G[Python Backend]
    G --> H[Business Logic]
    H --> I[Worker Discovery]
    H --> J[Booking Management]
    H --> K[Financial Settlement]
    H --> L[Membership Management]
    I --> M[(SQLite Database)]
    J --> M
    K --> M
    L --> M
```

### Presentation Layer

The presentation layer is developed using HTML, CSS and JavaScript. It provides responsive interfaces, interactive service cards, booking forms, dashboards, navigation controls and visual feedback.

### Business Logic Layer

The Python backend manages worker eligibility, service booking, request expiration, job assignment, financial calculations, membership enforcement and administrative operations.

### Database Layer

SQLite provides persistent storage for workers, bookings, dispatch requests, payments, reviews, platform settings and support tickets.

### Synchronization Layer

The frontend periodically retrieves updated marketplace information from the backend, providing synchronized booking updates across the customer, worker and administrator interfaces.

---

## Customer Portal

The Customer Portal enables users to discover and request professional home services through a simplified booking experience.

### Customer Features

- Browse available home services.
- Search and filter service categories.
- View estimated service prices.
- View estimated service durations.
- Enter service requirements and issue descriptions.
- Provide service address information.
- Select immediate or scheduled booking information.
- Customize the nearby worker search radius.
- Track worker assignment.
- Monitor service progress.
- Cancel eligible bookings.
- View completed booking history.
- Access invoice and settlement information.
- Submit ratings and reviews.
- Raise customer support tickets.

The customer interface is designed to reduce the complexity of finding reliable home service professionals and managing service requests.

---

## Worker Dashboard

The Worker Dashboard provides service professionals with an operational interface for managing availability, incoming requests, assigned jobs, earnings and membership requirements.

### Worker Features

- Online and offline availability controls.
- Nearby customer booking alerts.
- Live request countdown.
- Customer issue descriptions.
- Estimated travel distance.
- Job acceptance functionality.
- Assigned booking management.
- Service fulfillment workflow.
- Invoice amount entry.
- Automated commission calculation.
- Gross earnings monitoring.
- Net payout monitoring.
- Completed order tracking.
- Membership progress monitoring.
- Membership renewal functionality.
- Support ticket management.

### Worker Performance Indicators

| KPI | Description |
|---|---|
| Worker Rating | Average customer feedback rating |
| Completed Orders | Total successfully completed jobs |
| Gross Earnings | Total generated service revenue |
| Platform Commission | Total commission charged |
| Net Earnings | Worker earnings after commission |
| Membership Status | Active, Due or Expired |
| Membership Progress | Completed orders in the current cycle |
| Availability | Current worker operational status |

---

## Admin Control Center

The Admin Control Center provides centralized visibility into marketplace operations, worker performance, platform revenue and customer support.

The administrative interface is organized into five primary sections.

### 1. Overview Dashboard

Provides a consolidated summary of marketplace activity and financial performance.

- Total platform revenue.
- Total booking requests.
- Completed bookings.
- Cancelled bookings.
- Active workers.
- Approved workers.
- Registration revenue.
- Commission revenue.
- Membership revenue.

### 2. Worker Management

Allows administrators to monitor and manage service professionals.

- View worker profiles.
- Monitor worker ratings.
- Review completed orders.
- Inspect worker earnings.
- Approve workers.
- Suspend workers.
- Reactivate workers.
- Monitor membership status.

### 3. Booking Management

Provides visibility into marketplace-wide service requests.

- Booking identification.
- Requested service.
- Assigned professional.
- Current booking status.
- Final invoice amount.
- Platform commission.
- Worker payout.
- Booking history.

### 4. Platform Settings

Allows administrators to modify configurable business rules.

- Registration fee.
- Commission percentage.
- Membership fee.
- Initial membership threshold.
- Recurring membership threshold.
- Request expiration time.
- Default search radius.

### 5. Support Ticket Management

Provides administrative access to customer and worker support requests.

- View support tickets.
- Review reported issues.
- Monitor ticket status.
- Resolve support requests.

---

## Nearby Worker Discovery

HomeConnect uses the Haversine algorithm to calculate the geographic distance between customer and worker locations.

The algorithm determines the great-circle distance between two geographic coordinates.

### Haversine Formula

```text
a = sin²(Δlatitude / 2)
    + cos(latitude1)
    × cos(latitude2)
    × sin²(Δlongitude / 2)

c = 2 × atan2(√a, √(1 − a))

Distance = R × c

Earth Radius (R) = 6371 km
```

### Worker Eligibility Conditions

A worker must satisfy the following conditions before receiving a service request:

- Worker is online.
- Worker is available.
- Worker is approved.
- Worker is not suspended.
- Registration fee is marked as paid.
- Membership is active.
- Worker matches the requested service category.
- Worker is located within the selected search radius.

### Search Radius Configuration

| Parameter | Value |
|---|---:|
| Minimum Search Radius | 3 km |
| Default Search Radius | 5 km |
| Maximum Search Radius | 15 km |
| Default Request Timeout | 30 seconds |

### Demonstration Scenario

| Worker | Distance | Rating | Eligibility at 5 km |
|---|---:|---:|---|
| Kumar Plumbing | 1.2 km | 4.8 | Eligible |
| Ravi Pipe Solutions | 2.0 km | 4.9 | Eligible |
| Mani Sanitary Works | 3.1 km | 4.7 | Eligible |
| Suresh Handyman | 8.7 km | 4.6 | Outside Radius |

The current implementation uses predefined demonstration coordinates rather than live GPS tracking.

---

## Atomic First-Accept-Wins Booking Assignment

HomeConnect implements a transactional booking assignment mechanism to prevent multiple workers from accepting the same customer request.

When several eligible workers receive a booking request, they can attempt to accept the job within the configured request window.

The backend uses SQLite transactions to ensure that only the first valid acceptance succeeds.

```mermaid
flowchart TD
    A[Customer Creates Booking] --> B[Find Eligible Workers]
    B --> C[Broadcast Job Request]
    C --> D[Worker Kumar Accepts]
    C --> E[Worker Ravi Accepts]
    C --> F[Worker Mani Accepts]
    D --> G[Atomic SQLite Transaction]
    E --> G
    F --> G
    G --> H{Booking Still Available?}
    H -->|Yes| I[Assign Winning Worker]
    H -->|No| J[Reject Competing Acceptance]
    I --> K[Update Booking Status]
    K --> L[Invalidate Remaining Requests]
```

### Assignment Benefits

- Prevents duplicate job assignments.
- Maintains database consistency.
- Reduces booking conflicts.
- Supports concurrent acceptance attempts.
- Protects worker availability records.
- Improves marketplace operational reliability.

---

## Booking Lifecycle

Each booking follows a structured service fulfillment lifecycle.

```mermaid
flowchart TD
    A[Searching for Worker] --> B[Worker Assigned]
    B --> C[Worker On The Way]
    C --> D[Worker Arrived]
    D --> E[Service In Progress]
    E --> F[Service Completed]
    F --> G[Financial Settlement]
    G --> H[Customer Review]
    A --> I[Unassigned]
    A --> J[Cancelled]
    B --> J
    C --> J
    D --> J
    E --> J
```

### Booking Status Definitions

| Status | Description |
|---|---|
| SEARCHING | Searching for eligible nearby workers |
| ASSIGNED | Worker has accepted the booking |
| WORKER_ON_THE_WAY | Worker has started travelling |
| ARRIVED | Worker has reached the customer |
| IN_PROGRESS | Service work has started |
| COMPLETED | Service has been successfully completed |
| CANCELLED | Booking has been cancelled |
| UNASSIGNED | No valid worker acceptance remains |

Booking status updates are recorded in the database to maintain an operational history.

---

## Commission and Revenue Model

HomeConnect incorporates a configurable commission-based business model.

The platform receives a percentage of each completed service invoice, while the remaining amount is allocated to the service professional.

### Default Revenue Structure

| Revenue Component | Default Value |
|---|---:|
| Platform Commission | 15% |
| Worker Payout | 85% |
| Worker Registration Fee | ₹10 |
| Membership Renewal Fee | ₹499 |

### Example Financial Settlement

For a completed service valued at ₹1,000:

| Financial Component | Amount |
|---|---:|
| Total Customer Invoice | ₹1,000 |
| Platform Commission | ₹150 |
| Worker Net Payout | ₹850 |

### Financial Calculation

```text
Platform Commission = Service Amount × Commission Rate / 100

Worker Net Payout = Service Amount − Platform Commission

Total Platform Revenue =
    Commission Revenue
    + Registration Revenue
    + Membership Revenue
```

Financial records are maintained in SQLite. Monetary values are stored as integer paise to reduce floating-point calculation errors.

All financial transactions in the current version are simulated.

---

## Milestone Membership Management

HomeConnect introduces a milestone-based membership model that links renewal requirements to completed service orders.

### Initial Membership

Newly seeded workers receive an active membership cycle covering the first 50 completed orders.

### Membership Trigger

Upon reaching the configured initial threshold:

- Membership status changes to DUE.
- Acceptance of new bookings is restricted.
- The worker must renew membership before accepting new jobs.

### Membership Renewal

Workers can restore their active membership by recording a simulated ₹499 membership payment.

The renewal resets the current membership cycle and provides access to the next 150 completed orders.

| Membership Stage | Order Limit | Renewal Fee |
|---|---:|---:|
| Initial Cycle | 50 | Free |
| First Renewal | 150 | ₹499 |
| Subsequent Renewals | 150 per cycle | ₹499 |

```mermaid
flowchart TD
    A[Active Membership] --> B[Complete 50 Orders]
    B --> C[Membership Due]
    C --> D[New Job Acceptance Restricted]
    D --> E[Pay Membership Fee]
    E --> F[Membership Reactivated]
    F --> G[Next 150 Orders]
    G --> C
```

The membership thresholds and renewal amount can be modified through the administrative settings interface.

---

## Database Architecture

HomeConnect uses SQLite for persistent storage and transaction management.

The web implementation contains eight primary database tables.

| Database Table | Purpose |
|---|---|
| workers | Worker profiles, availability, locations, earnings and membership |
| bookings | Customer service requests and booking information |
| requests | Worker dispatch requests, distances and acceptance status |
| settings | Configurable platform rules |
| history | Booking lifecycle audit records |
| payments | Simulated registration, service and membership payments |
| reviews | Customer ratings and feedback |
| tickets | Customer and worker support tickets |

### Database Relationship Diagram

```mermaid
flowchart LR
    A[Workers] --> B[Bookings]
    A --> C[Requests]
    B --> C
    B --> D[History]
    B --> E[Payments]
    B --> F[Reviews]
    A --> E
    G[Settings] --> B
    G --> A
    H[Tickets] --> I[Admin Dashboard]
```

The diagram represents logical relationships between application records. The prototype does not declare SQL foreign-key constraints for all relationships.

The database is automatically generated during the first execution of the application.

---

## API Reference

The frontend communicates with the Python backend using HTTP requests and JSON responses.

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Load the HomeConnect website |
| GET | /api/state | Retrieve marketplace information |
| POST | /api/action | Perform marketplace operations |

### Supported API Actions

| Action | Functionality |
|---|---|
| book | Create a service booking |
| accept | Accept a booking request |
| advance | Update service progress |
| cancel | Cancel a booking |
| renew | Renew worker membership |
| toggle | Change worker availability |
| govern | Perform worker administration |
| setting | Update platform settings |
| review | Submit customer feedback |
| ticket | Create a support ticket |
| resolve | Resolve a support ticket |

### Example Booking Request

```json
{
  "op": "book",
  "service": "Tap Repair",
  "description": "Kitchen tap leakage",
  "address": "Indiranagar, Bengaluru",
  "radius": 5,
  "schedule": ""
}
```

The current API is designed for local demonstration purposes rather than public production access.

---

## Project Structure

```text
HomeConnect/
│
├── app.py
│   └── Python backend, database and business logic
│
├── static/
│   │
│   ├── index.html
│   │   └── Website structure and user interfaces
│   │
│   ├── style.css
│   │   └── Responsive design and styling
│   │
│   └── app.js
│       └── Frontend interaction and API integration
│
├── homeconnect.db
│   └── Automatically generated SQLite database
│
└── README.md
    └── Complete project documentation
```

---

## Installation and Execution

### Prerequisites

Ensure the following software is available:

- Python 3
- Visual Studio Code
- Modern Web Browser
- Git (optional)

### Step 1: Download the Repository

Download or clone the GitHub repository and extract the project folder.

### Step 2: Open the Project

Open Visual Studio Code and select:

```text
File → Open Folder → HomeConnect
```

### Step 3: Open the Terminal

```text
Ctrl + J
```

### Step 4: Run the Application

```bash
python app.py
```

Alternatively, on Windows:

```bash
py app.py
```

### Step 5: Access the Website

Open the following URL in your browser:

```text
http://localhost:8000
```

### Step 6: Explore the Application

Use the role selector to access:

- Customer Portal
- Worker Dashboard
- Admin Control Center
- Section 40 Verification Simulator

The SQLite database and demonstration records will be generated automatically.

### Stop the Application

```bash
Ctrl + C
```

No additional Python package installation is required.

---

## Testing and Verification

HomeConnect includes an interactive Section 40 verification simulator that demonstrates the marketplace's core operational workflow.

### Verification Workflow

1. Create a customer service request.
2. Discover eligible nearby workers.
3. Exclude workers outside the selected radius.
4. Simulate concurrent booking acceptance.
5. Verify atomic worker assignment.
6. Advance the assigned booking through service stages.
7. Complete the service using a ₹1,000 invoice.
8. Verify ₹150 platform commission.
9. Verify ₹850 worker payout.
10. Verify completed order increments.
11. Inspect membership status and booking records.

The concurrent acceptance test allows either eligible competing worker to win the transaction.

### Suggested Test Cases

| Test Scenario | Expected Result |
|---|---|
| Worker Outside Search Radius | No request dispatched |
| Offline Worker | Excluded from dispatch |
| Suspended Worker | Excluded from dispatch |
| Concurrent Job Acceptance | Only one worker assigned |
| Expired Booking Request | Acceptance rejected |
| Service Completion | Financial settlement recorded |
| Duplicate Completion | Invalid transition rejected |
| Membership Threshold Reached | Membership becomes due |
| Membership Renewal | Membership becomes active |
| Booking Cancellation | Assigned worker becomes available |
| Duplicate Customer Review | Duplicate review rejected |

These scenarios provide a foundation for functional testing. They do not represent a complete production testing certification.

---

## Business Benefits

HomeConnect demonstrates how digital marketplace technology can improve service accessibility and operational efficiency.

### Customer Benefits

- Convenient service discovery.
- Simplified booking experience.
- Transparent estimated pricing.
- Service progress visibility.
- Access to customer feedback and support.

### Worker Benefits

- Centralized job request management.
- Improved visibility into potential service opportunities.
- Transparent earnings calculations.
- Flexible availability management.
- Membership progress monitoring.

### Platform Benefits

- Automated commission calculations.
- Multiple simulated revenue streams.
- Centralized operational monitoring.
- Reduced duplicate booking conflicts.
- Configurable business policies.
- Improved visibility into worker performance.

---

## Skills Demonstrated

### Full-Stack Development

- Python backend development
- HTML5 website development
- CSS3 responsive design
- JavaScript programming
- Frontend and backend integration
- HTTP API development
- JSON data handling

### Database Management

- SQLite database development
- SQL operations
- Relational data modelling
- Transaction management
- Persistent data storage
- Database consistency
- Audit history management

### Business Logic and Algorithms

- Haversine distance calculation
- Location-based worker matching
- Concurrent booking management
- Atomic transactions
- Commission calculation
- Revenue management
- Membership automation
- Workflow management

### Software Development

- Client-server architecture
- Modular application development
- Debugging
- Functional testing
- Error handling
- Technical documentation
- GitHub repository management

---

## Future Enhancements

HomeConnect can be further developed into a production-ready marketplace by introducing the following features:

- Secure customer and worker registration.
- Role-based authentication and authorization.
- OTP-based mobile verification.
- Live GPS location tracking.
- Google Maps integration.
- Automated address geocoding.
- Secure UPI and online payment integration.
- Payment verification and refund management.
- Real-time WebSocket notifications.
- Email and SMS notifications.
- AI-powered service recommendations.
- Intelligent worker assignment.
- Advanced business analytics dashboards.
- Downloadable financial reports.
- Automated scheduled booking dispatch.
- Customer loyalty programs.
- Cloud database integration.
- Automated unit and integration testing.
- Production security controls.
- Cloud deployment and monitoring.
- Android and iOS application integration.

---

## Project Limitations

HomeConnect is currently developed as a local educational full-stack prototype.

- Payments and membership renewals are simulated.
- Customer and worker locations use predefined coordinates.
- Role switching is not secure user authentication.
- Scheduled booking details are stored, but dispatch occurs immediately.
- Synchronization is implemented using periodic API polling.
- Worker matching is performed at the service-category level.
- The web implementation uses a simplified eight-table database.
- Production deployment and complete browser testing have not been performed.

These limitations provide opportunities for future development and production-level improvements.

---

## Learning Outcomes

Through the development of HomeConnect, this project demonstrates practical understanding of designing and implementing an end-to-end digital service marketplace.

The application combines frontend development, backend programming, database management, geographical algorithms, concurrent transaction handling, financial calculations and administrative operations within a unified software solution.

The project also demonstrates the ability to translate real-world business requirements into structured software workflows and interactive user experiences.

---

## Conclusion

HomeConnect is a comprehensive full-stack home services marketplace prototype that integrates customer convenience, worker operations and administrative governance into a single digital platform.

By combining location-based worker discovery, atomic booking assignment, service lifecycle management, automated commission settlement and milestone-based membership management, the application demonstrates a practical approach to developing modern marketplace software.

The project serves as a strong portfolio demonstration of full-stack web development, Python programming, database management, business process automation, software architecture and problem-solving capabilities.

HomeConnect provides a solid foundation for future development into a secure, scalable and commercially viable home services marketplace.

---

## Developer Information

**Project Name:** HomeConnect

**Project Type:** Full-Stack Web Development

**Domain:** Home Services Marketplace

**Frontend:** HTML5, CSS3, JavaScript

**Backend:** Python

**Database:** SQLite

**Development Environment:** Visual Studio Code

**Version Control:** GitHub

---

## Support

If you find this project useful:

- Star this repository.
- Explore the source code.
- Suggest improvements.
- Share feedback.
- Contribute to future enhancements.

---

### HomeConnect — Every Home Service, One App.

**Connecting Customers. Empowering Professionals. Simplifying Home Services.**
