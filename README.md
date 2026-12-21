# School Management System — Akyeremade M/A JHS

A complete, ready-to-run school system: admin dashboard, teacher portal, student/parent portal,
automatic terminal reports, mark-entry tracker, fees with receipts, SMS/WhatsApp alerts, timetable,
attendance, e-books and one-click end-of-year promotion.

**No installation of libraries is needed.** It uses only Python (3.8 or newer) and a built-in SQLite database.

---

## 1. Run it (2 minutes)

1. Install **Python 3.8+** from python.org (tick *“Add Python to PATH”* on Windows).
2. Open this folder in **VS Code** (`File → Open Folder…`).
3. Open the terminal (`Ctrl + ~`) and run:

```bash
python run.py --demo      # first time: loads sample teachers, students, scores and fees
```

4. Open **http://localhost:8000** in your browser.

Or press **F5** in VS Code and choose **“Run with DEMO data”**. (Windows: double-click `start-windows.bat`.)

### Sign-in details

| Who | Username | Password |
|---|---|---|
| Headmaster (admin) | `admin` | `ChangeMe123!` (you must change it at first sign-in) |
| Demo teachers | `T001` … `T005` | `teacher123` |
| Demo student | `AKY260001` | `student123` |
| Demo parent | `PAKY260001` | `student123` |

When you are ready for real use: stop the server, delete the `data/` folder, and start with `python run.py` (no `--demo`).
Then add your own classes, teachers and students. New student/teacher passwords are generated and shown once (printable slips).

### Letting other computers / phones use it
Run `python run.py --host 0.0.0.0` on the school computer, then open `http://<that-computer's-IP>:8000` from other devices on the same Wi-Fi.
(For access from the internet you should put it behind HTTPS — see *Going live* below.)

---

## 2. What is included (mapped to your requirements)

| Your requirement | Where it is |
|---|---|
| **1. Admin dashboard** – add/remove students, fees, admission numbers, biodata, guardian, medical notes, one-click promotion, timetable | Students, Fees & Payments, Promotion, Timetable, Classes & Subjects, Dashboard |
| **2. Student/Parent portal** – sign in/out, results, fees, profile, guardian, e-books, timetable, subjects | Students log in with their admission number; parents with `P` + admission number |
| **3. SMS & WhatsApp alerts** – fee receipts, arrears, absences, closing/reopening | SMS / WhatsApp page, Settings → SMS & WhatsApp |
| **4. Automated terminal report** – totals, grades, subject/class positions with show/hide toggle, automatic remarks, print/PDF | Results & Reports (toggle in Classes & Subjects or on the Results page) |
| **5. Mark entry tracker** | Mark Entry Tracker (progress per teacher/subject, unlock, SMS reminders) |
| **6. Teacher portal** – enter scores, timetable, attendance | Teachers see only their own classes and subjects |
| **7. Sign in / sign out** | Secure login for everyone + daily **Clock in / Clock out** for staff (admin sees who is in) |

### Extra things added
- Auto-generated admission numbers (`AKY260001`), photos, CSV import of students, printable login slips
- Fee items per class level, one-click term bills (never double-billed), discounts/scholarships, receipts, voiding with reason, arrears list
- Lock-on-submit for scores (admin can unlock), score validation against the maximum, live grade preview
- Class teacher remarks (conduct, attitude, interest) + automatic remarks you can edit in the grading scale
- Release/hide results from parents per class and term
- Promotion preview with per-student override (repeat/skip), fee-arrears warning, and **Undo**
- Timetable clash detection (a teacher cannot be in two classes at once), printable
- Announcements, audit log, sign-in log, one-click database backup
- Editable grading scale (default Ghana BECE 1–9), SBA/exam split (default 50/50), school periods

---

## 3. Project layout (where to edit things)

```
run.py                  start the program (python run.py --help)
app/
  config.py             ⭐ defaults: school name, SBA/exam split, SMS templates, periods, admin password
  server.py             web server, sessions, security headers
  framework.py          tiny router (@route) + database helper
  db.py                 ⭐ database tables (SCHEMA), default grading scale & subjects
  demo.py               sample data
  routes/               ⭐ the API – one file per area
    auth.py  people.py  fees.py  academics.py  promotion.py  comms.py  system.py
  services/
    grading.py          grade lookup + ranking (ties share a position)
    reports.py          terminal report calculation
    notify.py           SMS/WhatsApp queue and gateway adapters
static/
  index.html
  css/app.css           ⭐ colours are variables at the top (--brand, --gold)
  js/core.js            shared helpers (api calls, modals, toasts)
  js/main.js            login, menu per role, page router
  js/pages/*.js         ⭐ one file per screen
tests/test_system.py    automated tests (F5 → “Run tests”)
data/                   created on first run: school.db, e-books, photos  (BACK THIS UP)
```

### Pictures
- **School logo and sign-in background:** Settings → School & term → *School logo* / *Sign-in page background* (choose a file, no code needed). The logo also appears in the menu and on report cards.
- **Student photos:** Students → click a student → *Upload photo*. **Teacher photos:** Teachers & Staff → *Photo*. Photos show on the profile, top bar and report cards.

### Classes (e.g. JHS 1A and JHS 1B)
Classes & Subjects → *+ Add class*: name `JHS 1B`, level `JHS 1`, stream `B`. Do the same for 2B and 3B. Promotion moves A→A and B→B using the stream letter.

### Recipes
- **Change colours / logo text:** edit the `:root` variables at the top of `static/css/app.css`.
- **Change grading or remarks:** Settings → Grading scale (no code needed).
- **Add a new screen:** create `static/js/pages/mypage.js` exporting `default async function (el, args)`, then add it to `PAGES` and `NAV` in `static/js/main.js`.
- **Add a new API:** in any file under `app/routes/`:
  ```python
  @route("GET", "/api/hello", roles=("admin",))
  def hello(ctx):
      return {"message": "Hello " + ctx.user["full_name"]}
  ```
  and import the module in `app/routes/__init__.py` if it is a new file.
- **Add a database column:** add it to `SCHEMA` in `app/db.py`. For an existing database run an `ALTER TABLE` once (use the *SQLite Viewer* extension or `sqlite3 data/school.db`).
- The browser always loads fresh files — just edit, save and refresh (restart Python only after changing `.py` files).

---

## 4. Real SMS & WhatsApp

Until configured, the system runs in **Simulation** mode (messages are recorded in the Outbox but not sent).

1. Create an account with **Arkesel** (arkesel.com) or **mNotify** (mnotify.net), register a Sender ID and buy SMS credit.
2. Go to **Settings → SMS & WhatsApp**, choose the provider, paste the API key, save.
3. On **SMS / WhatsApp → Quick alerts**, send yourself a **test SMS**.

Notes:
- The gateway adapters are in `app/services/notify.py` (about 10 lines each). Gateways occasionally change their APIs, so check the provider's current documentation if a test fails — the Outbox shows the exact error.
- **WhatsApp:** without Meta's *WhatsApp Cloud API* credentials, each message appears in the Outbox with an **Open WhatsApp** button (one tap to send from the school phone). With credentials (Settings), messages are sent automatically; Meta only allows free-form messages to people who recently messaged you, otherwise approved templates are required.
- Automatic messages: fee receipt (when you record a payment), absence alerts (when marking attendance), arrears reminders, closing/reopening dates.

---

## 5. Reports and PDF

Report cards are formatted for A4. Click **Print** and choose **“Save as PDF”** as the printer in your browser to get a PDF.
“Print all report cards” prints the whole class, one card per page.

---

## 6. Security & backups

- Passwords are hashed (PBKDF2). Failed sign-ins are rate-limited. Sessions expire after 12 idle hours. Teachers can only reach their own classes; students/parents can only see their own record; results stay hidden until released.
- **Back up weekly:** Settings → Accounts & security → *Download backup* (or copy `data/school.db` and the `data/ebooks` and `data/photos` folders).
- **Going live on the internet:** run behind an HTTPS reverse proxy (Caddy or nginx) and set the cookie to `Secure` in `app/routes/auth.py`. For a school LAN, plain HTTP is common but anyone on the network can see traffic, so use a strong admin password.

## 7. Tests

`python -m unittest discover -s tests -v` — covers grading, ranking ties, score locking, permissions, fees, promotion + undo, timetable clashes, absence alerts and security checks.

## 8. Known limits

- One school, one server. SQLite comfortably handles hundreds of students and several simultaneous users.
- Parents get one login per child (siblings log in separately).
- SMS gateways were written to the providers' documented APIs but could not be tested against live accounts here — please do the test-SMS step.

## Score sheet (CAT format)
Teachers enter **CAT 1 (Ind. Test /20), CAT 2 (Grp Test /10), CAT 3 (Class Test /20), CAT 4 (Pro. Wk /10)** and the **Exam /100**.
The system works out the CAT total (/60), the class score (/50), the exam score (/50), the grand total (/100), the
position (ties share a position) and the grade, live as the teacher types. The maximums can be changed in
Settings -> School & term -> "Score entry sheet".

## Logins sent by SMS
Adding a student (or importing a CSV) or a teacher can SMS the login straight away. Students and parents get one SMS to the
guardian's phone with both logins; teachers get theirs on their own phone. A password reset can be sent by SMS the same way.

## Level coordinators (JHS 1, JHS 2, JHS 3)
Add a teacher, set "Level coordinator" and a username such as `JHS1`. That login can enter scores, take attendance, write
remarks and use the Mark Entry Tracker for every class in its level (1A and 1B), and nothing outside it.

## Phones, tablets and installing as an app
Open `http://<server address>:8000` on any device on the same Wi-Fi. On https:// (or on the server itself at localhost) the
browser also offers **Install app**. See the chat notes for step-by-step instructions.
