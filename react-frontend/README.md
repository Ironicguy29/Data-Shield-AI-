# 🎨 DataShield LLM - React Frontend

Modern, beautiful, and interactive frontend for DataShield LLM built with React, Vite, and Tailwind CSS.

## ✨ Features

- 🎯 **Live Interactive Demo** - Real-time text analysis with before/after visualization
- 🎨 **Modern UI** - Beautiful gradients, animations, and responsive design
- 📊 **Risk Assessment** - Visual risk scoring and entity detection
- 🔄 **Real-time Updates** - See sensitive data being masked instantly
- 📱 **Fully Responsive** - Works perfectly on desktop, tablet, and mobile
- ⚡ **Lightning Fast** - Built with Vite for instant hot-reload

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd react-frontend
npm install
```

### 2. Start the Backend (Required)

In another terminal:
```bash
cd /Users/sohammmm/test
python3 backend/main.py
```

The backend must be running on `http://localhost:8000`

### 3. Start the Frontend

```bash
npm run dev
```

Frontend will be available at: **http://localhost:3000**

## 🎮 How to Use

1. **Open the app** at http://localhost:3000
2. **Try example prompts** or type your own text with sensitive data
3. **Click "Protect My Data"** to see DataShield in action
4. **View the results:**
   - Risk assessment
   - Before/After comparison
   - Detected entities list
   - Masked output ready for AI

## 🛠️ Tech Stack

- **React 18** - Modern React with hooks
- **Vite** - Next-generation frontend tooling
- **Tailwind CSS** - Utility-first CSS framework
- **Lucide React** - Beautiful icons
- **Axios** - HTTP client for API calls

## 📦 Project Structure

```
react-frontend/
├── src/
│   ├── components/
│   │   ├── LiveDemo.jsx       # Interactive demo component
│   │   ├── Features.jsx       # Features showcase
│   │   └── Stats.jsx          # Statistics display
│   ├── App.jsx                # Main application
│   ├── main.jsx               # Entry point
│   └── index.css              # Global styles
├── index.html                 # HTML template
├── package.json               # Dependencies
├── vite.config.js             # Vite configuration
└── tailwind.config.js         # Tailwind configuration
```

## 🎨 Features

### Live Demo Tab
- Real-time text analysis
- Example prompts for quick testing
- Before/After comparison
- Entity detection visualization
- Risk scoring

### Features Tab
- 6 core features explained
- Detection types showcase
- Industry use cases
- Beautiful card layouts

## 🔌 API Integration

The frontend connects to the backend API at `http://localhost:8000`

**Endpoints used:**
- `POST /api/v1/analyze` - Analyze text for sensitive data

**CORS is handled** through Vite proxy configuration.

## 🎯 Example Use Cases

Try these in the demo:

1. **Healthcare**: Patient data with SSN, email, phone
2. **Finance**: Credit card, account numbers, email
3. **Personal**: Name, address, phone, email

## 🚧 Troubleshooting

### "Failed to connect to backend"

**Solution:**
```bash
# Make sure backend is running
cd /Users/sohammmm/test
python3 backend/main.py
```

### Port 3000 already in use

**Solution:**
```bash
# Change port in vite.config.js or use:
PORT=3001 npm run dev
```

### Dependencies not installing

**Solution:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## 📸 Screenshots

- Beautiful gradient hero section
- Interactive text input with live analysis
- Risk assessment dashboard
- Before/After comparison cards
- Entity detection list
- Features showcase grid

## 🎨 Customization

### Change Colors

Edit `tailwind.config.js`:
```javascript
colors: {
  primary: '#667eea',    // Change primary color
  secondary: '#764ba2',  // Change secondary color
}
```

### Add New Features

1. Create component in `src/components/`
2. Import in `App.jsx`
3. Add to navigation

## 🚀 Build for Production

```bash
npm run build
```

Output will be in `dist/` folder.

## 🌟 What Makes This Special

- ✨ Modern glassmorphism effects
- 🎨 Beautiful gradient backgrounds
- 💫 Smooth animations and transitions
- 📱 Mobile-first responsive design
- 🎯 Intuitive user experience
- ⚡ Blazing fast performance

## 🤝 Contributing

Feel free to customize and enhance the UI!

## 📄 License

MIT License - Same as the main project

---

**Ready to see it in action?** Run `npm run dev` and visit http://localhost:3000! 🚀
