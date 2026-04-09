from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

html_content = """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shaurya's Dashboard</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/lucide@latest"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: { sans: ['"Plus Jakarta Sans"', 'sans-serif'] },
                    colors: {
                        glass: 'rgba(255, 255, 255, 0.1)',
                        glassDark: 'rgba(0, 0, 0, 0.2)'
                    }
                }
            }
        }
    </script>
    <style>
        body { font-family: 'Plus Jakarta Sans', sans-serif; overflow-x: hidden; }
        
        /* Dynamic Animated Background */
        .bg-animated {
            background: linear-gradient(-45deg, #f3f4f6, #e5e7eb, #d1d5db, #f9fafb);
            background-size: 400% 400%;
            animation: gradient 15s ease infinite;
        }
        .dark .bg-animated {
            background: linear-gradient(-45deg, #0f172a, #1e1b4b, #022c22, #171717);
            background-size: 400% 400%;
            animation: gradient 15s ease infinite;
        }
        @keyframes gradient {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Glassmorphism Panels */
        .glass-panel {
            background: rgba(255, 255, 255, 0.6);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.3);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.05);
        }
        .dark .glass-panel {
            background: rgba(17, 24, 39, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.05);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        }

        /* Split Text Animation */
        .split-char {
            display: inline-block;
            opacity: 0;
            transform: translateY(20px);
            animation: splitAnim 0.6s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
        }
        @keyframes splitAnim {
            to { opacity: 1; transform: translateY(0); }
        }

        /* Scrollbar */
        ::-webkit-scrollbar { width: 8px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
        .dark ::-webkit-scrollbar-thumb { background: #475569; }

        /* Smooth Tab Transitions */
        .tab-content { display: none; opacity: 0; transition: opacity 0.3s ease-in-out; }
        .tab-content.active { display: block; opacity: 1; animation: fadeIn 0.4s ease forwards; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

        /* Dark Mode PDF Hack */
        .dark .pdf-container { filter: invert(0.9) hue-rotate(180deg); }
        
        /* Custom Checkbox */
        .custom-checkbox {
            appearance: none; width: 1.25rem; height: 1.25rem; border-radius: 0.25rem;
            border: 2px solid #6366f1; cursor: pointer; position: relative;
            transition: all 0.2s;
        }
        .custom-checkbox:checked { background-color: #6366f1; }
        .custom-checkbox:checked::after {
            content: '✓'; position: absolute; color: white;
            font-size: 0.8rem; top: 50%; left: 50%; transform: translate(-50%, -50%);
        }
    </style>
</head>
<body class="bg-animated text-gray-800 dark:text-gray-100 min-h-screen flex flex-col md:flex-row transition-colors duration-500">

    <nav class="glass-panel w-full md:w-64 md:min-h-screen p-6 flex flex-col border-r border-gray-200 dark:border-gray-800 z-10">
        <div class="flex items-center justify-between md:mb-10 mb-4">
            <div class="flex items-center space-x-3">
                <div class="w-10 h-10 rounded-full bg-gradient-to-tr from-indigo-500 to-purple-500 flex items-center justify-center text-white font-bold shadow-lg cursor-pointer hover:scale-105 transition-transform" onclick="toggleTheme()" title="Toggle Theme">
                    S
                </div>
                <h1 class="font-bold text-xl tracking-tight hidden md:block">Workspace</h1>
            </div>
            <button class="md:hidden p-2 rounded-lg bg-gray-200 dark:bg-gray-800" onclick="document.getElementById('nav-links').classList.toggle('hidden')">
                <i data-lucide="menu"></i>
            </button>
        </div>

        <div id="nav-links" class="hidden md:flex flex-col space-y-2 flex-grow">
            <button onclick="switchTab('home')" class="nav-btn w-full flex items-center space-x-3 p-3 rounded-xl hover:bg-indigo-50 dark:hover:bg-indigo-900/30 transition-all text-left group">
                <i data-lucide="layout-dashboard" class="text-indigo-500 group-hover:scale-110 transition-transform"></i>
                <span class="font-medium">Dashboard</span>
            </button>
            <button onclick="switchTab('tracker')" class="nav-btn w-full flex items-center space-x-3 p-3 rounded-xl hover:bg-emerald-50 dark:hover:bg-emerald-900/30 transition-all text-left group">
                <i data-lucide="check-square" class="text-emerald-500 group-hover:scale-110 transition-transform"></i>
                <span class="font-medium">Tracker</span>
            </button>
            <button onclick="switchTab('add-test')" class="nav-btn w-full flex items-center space-x-3 p-3 rounded-xl hover:bg-rose-50 dark:hover:bg-rose-900/30 transition-all text-left group">
                <i data-lucide="calendar-plus" class="text-rose-500 group-hover:scale-110 transition-transform"></i>
                <span class="font-medium">Add Test</span>
            </button>
            <button onclick="switchTab('pdf-viewer')" class="nav-btn w-full flex items-center space-x-3 p-3 rounded-xl hover:bg-blue-50 dark:hover:bg-blue-900/30 transition-all text-left group">
                <i data-lucide="file-text" class="text-blue-500 group-hover:scale-110 transition-transform"></i>
                <span class="font-medium">PDF Viewer</span>
            </button>
            <button onclick="switchTab('misc')" class="nav-btn w-full flex items-center space-x-3 p-3 rounded-xl hover:bg-amber-50 dark:hover:bg-amber-900/30 transition-all text-left group">
                <i data-lucide="link" class="text-amber-500 group-hover:scale-110 transition-transform"></i>
                <span class="font-medium">Miscellaneous</span>
            </button>
        </div>

        <div class="glass-panel mt-auto p-4 rounded-2xl hidden md:flex flex-col items-center justify-center border border-white/40 dark:border-white/10 shadow-lg">
            <i data-lucide="clock" class="mb-2 text-indigo-500 opacity-80"></i>
            <div id="live-clock" class="text-2xl font-bold tracking-wider font-mono">00:00</div>
            <div id="live-date" class="text-xs text-gray-500 dark:text-gray-400 mt-1 uppercase tracking-widest">Date</div>
        </div>
    </nav>

    <main class="flex-grow p-4 md:p-8 overflow-y-auto z-10">
        
        <div id="home" class="tab-content active max-w-6xl mx-auto space-y-8">
            <div class="flex flex-col md:flex-row md:items-end justify-between gap-4">
                <div>
                    <h2 id="dynamic-greeting" class="text-4xl md:text-5xl font-extrabold tracking-tight mb-2"></h2>
                    <p id="motivational-quote" class="text-sm md:text-base text-gray-600 dark:text-gray-400 italic opacity-90"></p>
                </div>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div class="glass-panel p-6 rounded-3xl lg:col-span-2 flex flex-col relative overflow-hidden">
                    <div class="absolute top-0 right-0 w-32 h-32 bg-indigo-400/20 rounded-bl-full blur-2xl"></div>
                    <div class="flex items-center space-x-2 mb-4">
                        <i data-lucide="pen-tool" class="text-indigo-500"></i>
                        <h3 class="text-xl font-bold">Quick Notes</h3>
                    </div>
                    <textarea id="quick-notes" class="flex-grow w-full bg-transparent border-0 focus:ring-0 p-0 text-gray-700 dark:text-gray-300 resize-none outline-none leading-relaxed" placeholder="Jot down important thoughts, reminders, or formulas here..."></textarea>
                </div>

                <div class="glass-panel p-6 rounded-3xl flex flex-col">
                    <div class="flex items-center justify-between mb-4">
                        <div class="flex items-center space-x-2">
                            <i data-lucide="bell" class="text-rose-500"></i>
                            <h3 class="text-xl font-bold">Upcoming Tests</h3>
                        </div>
                    </div>
                    <div id="test-list-home" class="space-y-3 overflow-y-auto flex-grow max-h-48 pr-2">
                        </div>
                </div>
            </div>

            <div class="glass-panel p-6 rounded-3xl">
                <div class="flex flex-col md:flex-row md:items-center justify-between mb-6">
                    <div class="flex items-center space-x-2">
                        <i data-lucide="calendar" class="text-emerald-500"></i>
                        <h3 class="text-xl font-bold">Weekly Timetable & Attendance</h3>
                    </div>
                    <div class="mt-2 md:mt-0 px-4 py-2 bg-white/50 dark:bg-black/50 rounded-full font-bold shadow-sm">
                        Attendance: <span id="attendance-percentage" class="text-emerald-600 dark:text-emerald-400">0%</span>
                    </div>
                </div>
                
                <div class="overflow-x-auto rounded-xl border border-gray-200 dark:border-gray-700">
                    <table class="w-full text-left border-collapse whitespace-nowrap">
                        <thead>
                            <tr class="bg-gray-100/50 dark:bg-gray-800/50">
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300">Day</th>
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300 text-center">P1</th>
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300 text-center">P2</th>
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300 text-center">P3</th>
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300 text-center">P4</th>
                                <th class="p-4 font-semibold text-gray-600 dark:text-gray-300 text-center">P5</th>
                            </tr>
                        </thead>
                        <tbody id="timetable-body" class="divide-y divide-gray-200 dark:divide-gray-700">
                            </tbody>
                    </table>
                </div>
            </div>
        </div>

        <div id="tracker" class="tab-content max-w-5xl mx-auto space-y-6">
            <div class="mb-8">
                <h2 class="text-3xl font-extrabold mb-2">Class 10 Syllabus Tracker</h2>
                <p class="text-gray-500">Monitor your NCERT completion status systematically.</p>
            </div>
            <div id="tracker-container" class="space-y-4">
                </div>
        </div>

        <div id="add-test" class="tab-content max-w-2xl mx-auto">
            <div class="glass-panel p-8 rounded-3xl mt-10">
                <div class="flex items-center space-x-3 mb-8">
                    <div class="p-3 bg-rose-100 dark:bg-rose-900/50 text-rose-600 rounded-2xl">
                        <i data-lucide="calendar-plus"></i>
                    </div>
                    <h2 class="text-3xl font-extrabold">Schedule a Test</h2>
                </div>
                
                <form id="add-test-form" class="space-y-6">
                    <div>
                        <label class="block text-sm font-medium mb-2 opacity-80">Subject</label>
                        <select id="test-subject" class="w-full p-3 rounded-xl bg-white/50 dark:bg-black/50 border border-gray-300 dark:border-gray-600 focus:outline-none focus:ring-2 focus:ring-rose-500 transition-all text-gray-900 dark:text-white" required>
                            <option value="">Select Subject</option>
                            <option value="Mathematics">Mathematics</option>
                            <option value="Science">Science</option>
                            <option value="Social Science">Social Science</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-sm font-medium mb-2 opacity-80">Chapter / Topic</label>
                        <input type="text" id="test-chapter" class="w-full p-3 rounded-xl bg-white/50 dark:bg-black/50 border border-gray-300 dark:border-gray-600 focus:outline-none focus:ring-2 focus:ring-rose-500 transition-all text-gray-900 dark:text-white" placeholder="e.g. Real Numbers" required>
                    </div>
                    <div>
                        <label class="block text-sm font-medium mb-2 opacity-80">Date & Time</label>
                        <input type="datetime-local" id="test-schedule" class="w-full p-3 rounded-xl bg-white/50 dark:bg-black/50 border border-gray-300 dark:border-gray-600 focus:outline-none focus:ring-2 focus:ring-rose-500 transition-all text-gray-900 dark:text-white" required>
                    </div>
                    <div>
                        <label class="block text-sm font-medium mb-2 opacity-80">Drive Link (Optional)</label>
                        <input type="url" id="test-link" class="w-full p-3 rounded-xl bg-white/50 dark:bg-black/50 border border-gray-300 dark:border-gray-600 focus:outline-none focus:ring-2 focus:ring-rose-500 transition-all text-gray-900 dark:text-white" placeholder="https://drive.google.com/...">
                    </div>
                    <button type="submit" class="w-full py-4 bg-rose-500 hover:bg-rose-600 text-white font-bold rounded-xl shadow-lg shadow-rose-500/30 transition-all transform hover:-translate-y-1">
                        Add to Schedule
                    </button>
                </form>
            </div>
        </div>

        <div id="pdf-viewer" class="tab-content h-full max-w-6xl mx-auto flex flex-col">
            <div class="mb-6 flex flex-col md:flex-row justify-between items-center bg-white/40 dark:bg-black/40 p-4 rounded-2xl backdrop-blur-md border border-white/20">
                <h2 class="text-2xl font-bold flex items-center mb-4 md:mb-0"><i data-lucide="file-text" class="mr-2 text-blue-500"></i> Document Viewer</h2>
                <label class="cursor-pointer bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded-full font-medium transition-colors shadow-md">
                    <span>Upload PDF</span>
                    <input type="file" id="pdf-upload" accept="application/pdf" class="hidden">
                </label>
            </div>
            <div class="flex-grow glass-panel rounded-3xl overflow-hidden relative shadow-2xl flex items-center justify-center pdf-container" style="min-height: 70vh;">
                <div id="pdf-placeholder" class="text-center opacity-50 flex flex-col items-center">
                    <i data-lucide="file-up" class="w-16 h-16 mb-4"></i>
                    <p>Upload a PDF to view it here</p>
                    <p class="text-sm mt-2">(Dark mode applied automatically)</p>
                </div>
                <iframe id="pdf-frame" class="w-full h-full absolute inset-0 hidden border-0" title="PDF Viewer"></iframe>
            </div>
        </div>

        <div id="misc" class="tab-content max-w-4xl mx-auto space-y-6">
            <h2 class="text-3xl font-extrabold mb-8">Quick Access Links</h2>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <a href="https://classroom.google.com" target="_blank" class="glass-panel p-8 rounded-3xl hover:scale-105 transition-transform group flex flex-col items-center justify-center text-center">
                    <div class="w-20 h-20 rounded-2xl bg-white flex items-center justify-center shadow-lg mb-4 p-4">
                        <svg viewBox="0 0 48 48" class="w-full h-full"><path fill="#FFC107" d="M43 40H5c-1.1 0-2-.9-2-2V10c0-1.1.9-2 2-2h38c1.1 0 2 .9 2 2v28c0 1.1-.9 2-2 2z"/><path fill="#4CAF50" d="M14 16h20v18H14z"/><path fill="#FFF" d="M24 23c-1.7 0-3-1.3-3-3s1.3-3 3-3 3 1.3 3 3-1.3 3-3 3zm0 2c-2.3 0-7 1.2-7 3.5V30h14v-1.5c0-2.3-4.7-3.5-7-3.5z"/></svg>
                    </div>
                    <h3 class="text-2xl font-bold group-hover:text-amber-500 transition-colors">Google Classroom</h3>
                    <p class="text-sm opacity-70 mt-2">Access assignments and announcements</p>
                </a>
                
                <a href="https://schoolpad.in" target="_blank" class="glass-panel p-8 rounded-3xl hover:scale-105 transition-transform group flex flex-col items-center justify-center text-center">
                    <div class="w-20 h-20 rounded-2xl bg-white flex items-center justify-center shadow-lg mb-4">
                        <i data-lucide="graduation-cap" class="w-12 h-12 text-indigo-600"></i>
                    </div>
                    <h3 class="text-2xl font-bold group-hover:text-indigo-500 transition-colors">SchoolPad</h3>
                    <p class="text-sm opacity-70 mt-2">Check circulars and school updates</p>
                </a>
            </div>
        </div>

    </main>

    <script>
        // --- Core Initialization & Icons ---
        lucide.createIcons();
        
        const NAME = "Shaurya";

        // --- Theme Management ---
        function toggleTheme() {
            document.documentElement.classList.toggle('dark');
            localStorage.setItem('theme', document.documentElement.classList.contains('dark') ? 'dark' : 'light');
        }
        if (localStorage.getItem('theme') === 'light') {
            document.documentElement.classList.remove('dark');
        }

        // --- Clock & Dynamic Greeting ---
        function updateTime() {
            const now = new Date();
            // Clock
            document.getElementById('live-clock').innerText = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
            document.getElementById('live-date').innerText = now.toLocaleDateString([], { weekday: 'short', month: 'short', day: 'numeric' });
            
            // Greeting split text logic (only update once on load to avoid re-triggering animation)
            if(!window.greetingSet) {
                const hr = now.getHours();
                let msg = 'Good morning';
                if (hr >= 12 && hr < 17) msg = 'Good afternoon';
                else if (hr >= 17) msg = 'Good evening';
                msg += `, ${NAME}`;

                const container = document.getElementById('dynamic-greeting');
                container.innerHTML = '';
                msg.split('').forEach((char, i) => {
                    const span = document.createElement('span');
                    span.innerText = char === ' ' ? '\\u00A0' : char;
                    span.className = 'split-char';
                    span.style.animationDelay = `${i * 0.05}s`;
                    container.appendChild(span);
                });
                window.greetingSet = true;
            }
        }
        setInterval(updateTime, 1000);
        updateTime();

        // --- Motivational Quote ---
        const quotes = [
            "The secret of getting ahead is getting started.",
            "It always seems impossible until it's done.",
            "Don't watch the clock; do what it does. Keep going.",
            "Future depends on what you do today.",
            "Believe you can and you're halfway there."
        ];
        // Pick one based on day of the year
        const dayOfYear = Math.floor((new Date() - new Date(new Date().getFullYear(), 0, 0)) / 1000 / 60 / 60 / 24);
        document.getElementById('motivational-quote').innerText = `"${quotes[dayOfYear % quotes.length]}"`;

        // --- Tab Navigation ---
        function switchTab(tabId) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
        }

        // --- Quick Notes ---
        const notesArea = document.getElementById('quick-notes');
        notesArea.value = localStorage.getItem('quickNotes') || '';
        notesArea.addEventListener('input', (e) => localStorage.setItem('quickNotes', e.target.value));

        // --- Timetable & Attendance ---
        const days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'];
        const periods = 5;
        let attendanceData = JSON.parse(localStorage.getItem('attendance')) || {};
        
        function renderTimetable() {
            const tbody = document.getElementById('timetable-body');
            tbody.innerHTML = '';
            let total = days.length * periods;
            let present = 0;

            days.forEach((day, dIdx) => {
                const tr = document.createElement('tr');
                tr.className = "hover:bg-gray-50/50 dark:hover:bg-gray-800/50 transition-colors";
                
                const tdDay = document.createElement('td');
                tdDay.className = "p-4 font-medium";
                tdDay.innerText = day;
                tr.appendChild(tdDay);

                for(let p = 1; p <= periods; p++) {
                    const key = `${dIdx}-${p}`;
                    const isChecked = attendanceData[key] || false;
                    if(isChecked) present++;

                    const td = document.createElement('td');
                    td.className = "p-4 text-center";
                    td.innerHTML = `<input type="checkbox" class="custom-checkbox" data-key="${key}" ${isChecked ? 'checked' : ''}>`;
                    tr.appendChild(td);
                }
                tbody.appendChild(tr);
            });

            // Update Percentage
            const pct = Math.round((present / total) * 100);
            document.getElementById('attendance-percentage').innerText = `${pct}%`;
        }
        
        document.getElementById('timetable-body').addEventListener('change', (e) => {
            if(e.target.type === 'checkbox') {
                attendanceData[e.target.dataset.key] = e.target.checked;
                localStorage.setItem('attendance', JSON.stringify(attendanceData));
                renderTimetable();
            }
        });
        renderTimetable();

        // --- Tracker (Class 10 Syllabus) ---
        const syllabus = {
            "Mathematics": ["Real Numbers", "Polynomials", "Linear Equations in Two Variables", "Quadratic Equations", "Arithmetic Progressions", "Triangles", "Coordinate Geometry", "Introduction to Trigonometry", "Some Applications of Trigonometry", "Circles", "Areas Related to Circles", "Surface Areas and Volumes", "Statistics", "Probability"],
            "Science": ["Chemical Reactions and Equations", "Acids, Bases and Salts", "Metals and Non-metals", "Carbon and its Compounds", "Life Processes", "Control and Coordination", "How do Organisms Reproduce?", "Heredity", "Light - Reflection and Refraction", "The Human Eye and the Colourful World", "Electricity", "Magnetic Effects of Electric Current", "Our Environment"],
            "Social Science": ["The Rise of Nationalism in Europe", "Nationalism in India", "Resources and Development", "Forest and Wildlife Resources", "Water Resources", "Agriculture", "Minerals and Energy Resources", "Power Sharing", "Federalism", "Gender, Religion and Caste", "Development", "Sectors of the Indian Economy", "Money and Credit"]
        };
        const tasks = ["NCERT Q/A", "One Shot", "Worksheet", "Question Bank"];
        let trackerData = JSON.parse(localStorage.getItem('tracker')) || {};

        function renderTracker() {
            const container = document.getElementById('tracker-container');
            container.innerHTML = '';

            for (const [subject, chapters] of Object.entries(syllabus)) {
                // Subject Card
                const subCard = document.createElement('div');
                subCard.className = "glass-panel rounded-2xl overflow-hidden shadow-sm";
                
                // Subject Header (Accordion toggle)
                const header = document.createElement('div');
                header.className = "p-5 bg-black/5 dark:bg-white/5 cursor-pointer flex justify-between items-center font-bold text-xl hover:bg-black/10 dark:hover:bg-white/10 transition-colors";
                header.innerHTML = `<span>${subject}</span> <i data-lucide="chevron-down" class="transition-transform duration-300"></i>`;
                
                // Chapters Container
                const chapContainer = document.createElement('div');
                chapContainer.className = "hidden divide-y divide-gray-200 dark:divide-gray-800";

                header.onclick = () => {
                    chapContainer.classList.toggle('hidden');
                    header.querySelector('i').classList.toggle('rotate-180');
                };

                chapters.forEach(chapter => {
                    const chapRow = document.createElement('div');
                    chapRow.className = "p-4 md:p-5 flex flex-col lg:flex-row lg:items-center justify-between hover:bg-white/30 dark:hover:bg-black/30 transition-colors gap-4";
                    chapRow.innerHTML = `<span class="font-medium text-lg">${chapter}</span>`;
                    
                    const taskGroup = document.createElement('div');
                    taskGroup.className = "flex flex-wrap gap-4 lg:gap-6";

                    tasks.forEach(task => {
                        const tKey = `${subject}|${chapter}|${task}`;
                        const isChecked = trackerData[tKey] || false;
                        
                        const label = document.createElement('label');
                        label.className = "flex items-center space-x-2 cursor-pointer group";
                        label.innerHTML = `
                            <input type="checkbox" class="custom-checkbox" data-tkey="${tKey}" ${isChecked ? 'checked' : ''}>
                            <span class="text-sm font-medium opacity-80 group-hover:opacity-100 transition-opacity">${task}</span>
                        `;
                        taskGroup.appendChild(label);
                    });
                    
                    chapRow.appendChild(taskGroup);
                    chapContainer.appendChild(chapRow);
                });

                subCard.appendChild(header);
                subCard.appendChild(chapContainer);
                container.appendChild(subCard);
            }
            lucide.createIcons(); // Re-init icons for dynamic content
        }

        document.getElementById('tracker-container').addEventListener('change', (e) => {
            if(e.target.dataset.tkey) {
                trackerData[e.target.dataset.tkey] = e.target.checked;
                localStorage.setItem('tracker', JSON.stringify(trackerData));
            }
        });
        renderTracker();

        // --- Add Test & Upcoming Tests ---
        let testData = JSON.parse(localStorage.getItem('tests')) || [];

        function renderTests() {
            const list = document.getElementById('test-list-home');
            list.innerHTML = '';
            
            // Sort tests by date
            const sortedTests = testData.sort((a,b) => new Date(a.date) - new Date(b.date)).filter(t => new Date(t.date) >= new Date(new Date().setHours(0,0,0,0)));

            if(sortedTests.length === 0) {
                list.innerHTML = '<div class="text-center opacity-50 py-4 text-sm">No upcoming tests scheduled. Enjoy!</div>';
                return;
            }

            sortedTests.forEach((test, idx) => {
                const d = new Date(test.date);
                const item = document.createElement('div');
                item.className = "p-3 bg-white/40 dark:bg-black/40 rounded-xl flex items-center justify-between border border-white/20 hover:scale-[1.02] transition-transform";
                item.innerHTML = `
                    <div class="flex flex-col">
                        <span class="font-bold text-rose-600 dark:text-rose-400">${test.subject}</span>
                        <span class="text-sm font-medium truncate max-w-[150px] md:max-w-[200px]" title="${test.chapter}">${test.chapter}</span>
                    </div>
                    <div class="text-right flex flex-col items-end">
                        <span class="text-sm font-bold bg-rose-100 dark:bg-rose-900/50 text-rose-800 dark:text-rose-200 px-2 py-1 rounded-lg">${d.toLocaleDateString([], {month:'short', day:'numeric'})}</span>
                        ${test.link ? `<a href="${test.link}" target="_blank" class="text-xs text-blue-500 hover:underline mt-1 flex items-center"><i data-lucide="external-link" class="w-3 h-3 mr-1"></i>Link</a>` : ''}
                    </div>
                `;
                list.appendChild(item);
            });
            lucide.createIcons();
        }

        document.getElementById('add-test-form').addEventListener('submit', (e) => {
            e.preventDefault();
            const newTest = {
                id: Date.now(),
                subject: document.getElementById('test-subject').value,
                chapter: document.getElementById('test-chapter').value,
                date: document.getElementById('test-schedule').value,
                link: document.getElementById('test-link').value
            };
            testData.push(newTest);
            localStorage.setItem('tests', JSON.stringify(testData));
            e.target.reset();
            renderTests();
            switchTab('home'); // Send user back to home to see it elegantly
        });
        renderTests();

        // --- PDF Viewer ---
        const pdfUpload = document.getElementById('pdf-upload');
        const pdfFrame = document.getElementById('pdf-frame');
        const pdfPlaceholder = document.getElementById('pdf-placeholder');

        pdfUpload.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if(file && file.type === "application/pdf") {
                const fileURL = URL.createObjectURL(file);
                pdfFrame.src = fileURL;
                pdfFrame.classList.remove('hidden');
                pdfPlaceholder.classList.add('hidden');
            }
        });

    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    return html_content

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
