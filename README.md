# HomeConnect — Every Home Service, One App

A local full-stack marketplace simulator using Python standard library, SQLite, HTML, CSS and JavaScript. No package installation required.

## Run in VS Code
1. Extract ZIP and open the HomeConnect folder.
2. Open Terminal and run `python app.py` (or `py app.py` on Windows).
3. Open http://localhost:8000 in your browser.
4. Use the top-right device selector to switch between customer, workers, admin and Section 40 demo.

## Manual test
Book Tap Repair with a 5 km radius. Switch to Ravi within 30 seconds and accept. Advance through four stages and enter ₹1,000. The default split is ₹150 commission and ₹850 payout. Ravi reaches order 50, then can renew membership for a simulated ₹499. Other workers lose the request. Review the completed booking as customer and inspect admin revenue.

## Implementation notes
SQLite BEGIN IMMEDIATE serializes acceptance and settlement. Money is stored in integer paise. Dispatch uses Haversine distance from a fixed demo coordinate. Browser polling refreshes every second. The database is generated automatically; stop the server and delete homeconnect.db to reset.

This is a web adaptation, not the original Android project. The schema is simplified to eight tables. Services, workers, estimates and payments are demo data; scheduled bookings store the requested time but dispatch immediately. Role switching is a simulator, not authentication. No live GPS, real payments, production authorization, push notifications or external integrations. Run only on localhost. The test runner changes the local database and depends on eligible workers and current settings. For production use add authentication, authorization, CSRF protections, payment verification, proper scheduling, geocoding and deployment security.
