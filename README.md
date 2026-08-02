🗓️ Daily Hub

A personal productivity app built with Next.js 14, TypeScript, and Tailwind CSS — designed to help you track your day, stay focused, and build consistent habits.

✨ Features
Mood Check-in — Log how you're feeling at the start of each day
Pomodoro Timer — Stay focused with timed work and break sessions
Task Tracker — Add tasks with expected vs actual time to improve estimation
Weekly View — Visualize your productivity across the week at a glance
Streak Tracking — Build momentum by maintaining daily streaks
Persistent Storage — All data saved locally via localStorage — no backend needed
🛠️ Tech Stack
Technology	Purpose
Next.js 14	App Router, SSR, file-based routing
TypeScript	Type safety across components
Tailwind CSS	Utility-first styling
localStorage	Client-side data persistence
🚀 Getting Started
Prerequisites
Node.js 18+
npm or yarn
Installation
bash
# Clone the repository
git clone https://github.com/Yaswanth0411/daily-hub.git

# Navigate into the project
cd daily-hub

# Install dependencies
npm install

# Start the development server
npm run dev

Open http://localhost:3000 in your browser.

📁 Project Structure
daily-hub/
├── app/
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Home / dashboard
│   └── globals.css         # Global styles
├── components/
│   ├── MoodCheckIn.tsx     # Daily mood logger
│   ├── PomodoroTimer.tsx   # Focus timer
│   ├── TaskTracker.tsx     # Task list with time tracking
│   ├── WeeklyView.tsx      # Weekly productivity chart
│   └── StreakTracker.tsx   # Habit streak display
├── lib/
│   └── localStorage.ts     # Storage utility helpers
├── types/
│   └── index.ts            # Shared TypeScript types
├── public/
└── tailwind.config.ts
📸 Screenshots

Add screenshots here once the app is deployed

🔮 Planned Improvements
 Backend integration (Supabase or Firebase)
 Authentication — save data per user
 Dark mode toggle
 Export weekly report as PDF
 Mobile app via PWA
🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

Built by Yaswanth as part of a full-stack learning journey 🚀
