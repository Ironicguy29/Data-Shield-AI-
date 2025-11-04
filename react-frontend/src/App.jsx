import { useState, useEffect } from 'react'
import { Shield, Lock, Eye, AlertTriangle, CheckCircle, Zap, Github, BookOpen } from 'lucide-react'
import LiveDemo from './components/LiveDemo'
import Features from './components/Features'
import Stats from './components/Stats'

function App() {
  const [activeTab, setActiveTab] = useState('demo')
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 20)
    }
    window.addEventListener('scroll', handleScroll)
    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className={`sticky top-0 z-50 transition-all duration-300 ${
        scrolled ? 'bg-slate-900/95 backdrop-blur-xl shadow-2xl border-b border-purple-500/20' : 'bg-transparent'
      }`}>
        <div className="container mx-auto px-4 sm:px-6 py-3 sm:py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2 sm:space-x-3">
              <div className="relative group">
                <div className="absolute inset-0 bg-gradient-to-r from-purple-600 to-pink-600 rounded-lg blur opacity-75 group-hover:opacity-100 transition duration-300"></div>
                <div className="relative bg-slate-900 p-1.5 sm:p-2 rounded-lg">
                  <Shield className="w-6 h-6 sm:w-8 sm:h-8 text-purple-400" />
                </div>
              </div>
              <div>
                <h1 className="text-lg sm:text-2xl font-bold bg-gradient-to-r from-purple-400 via-pink-400 to-purple-400 bg-clip-text text-transparent">
                  DataShield LLM
                </h1>
                <p className="text-xs sm:text-sm text-gray-400 hidden sm:block">AI Privacy Protection Platform</p>
              </div>
            </div>
            <div className="flex items-center space-x-2 sm:space-x-4">
              <button
                onClick={() => setActiveTab('demo')}
                className={`px-3 sm:px-6 py-1.5 sm:py-2 rounded-xl font-medium transition-all duration-300 text-sm sm:text-base ${
                  activeTab === 'demo'
                    ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white shadow-lg shadow-purple-500/50'
                    : 'text-gray-300 hover:text-white hover:bg-white/10'
                }`}
              >
                Demo
              </button>
              <button
                onClick={() => setActiveTab('features')}
                className={`px-3 sm:px-6 py-1.5 sm:py-2 rounded-xl font-medium transition-all duration-300 text-sm sm:text-base ${
                  activeTab === 'features'
                    ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white shadow-lg shadow-purple-500/50'
                    : 'text-gray-300 hover:text-white hover:bg-white/10'
                }`}
              >
                Features
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <div className="relative overflow-hidden py-12 sm:py-20">
        {/* Animated Background */}
        <div className="absolute inset-0 overflow-hidden">
          <div className="absolute w-96 h-96 -top-48 -left-48 bg-purple-600 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob"></div>
          <div className="absolute w-96 h-96 -top-48 -right-48 bg-pink-600 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-2000"></div>
          <div className="absolute w-96 h-96 top-48 left-1/2 -translate-x-1/2 bg-indigo-600 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-4000"></div>
        </div>

        <div className="container mx-auto px-4 sm:px-6 text-center relative z-10">
          <div className="inline-block mb-4 sm:mb-6">
            <div className="bg-gradient-to-r from-purple-600/20 to-pink-600/20 backdrop-blur-sm border border-purple-500/30 rounded-full px-4 sm:px-6 py-2 text-sm text-purple-300">
              🚀 Production-Ready Privacy Protection
            </div>
          </div>
          
          <h2 className="text-3xl sm:text-6xl lg:text-7xl font-black mb-4 sm:mb-6 bg-gradient-to-r from-white via-purple-200 to-pink-200 bg-clip-text text-transparent leading-tight">
            Secure Your AI.<br className="hidden sm:block" />Protect Your Users.
          </h2>
          
          <p className="text-base sm:text-xl text-gray-300 mb-8 sm:mb-12 max-w-3xl mx-auto leading-relaxed px-4">
            Enterprise-grade data protection for AI applications. Detect, mask, and encrypt sensitive information before it reaches your LLM.
          </p>
          
          <div className="flex flex-wrap justify-center gap-3 sm:gap-4 px-4">
            {[
              { icon: CheckCircle, text: 'AES-256', color: 'from-green-500 to-emerald-500' },
              { icon: Zap, text: '<100ms', color: 'from-yellow-500 to-orange-500' },
              { icon: Lock, text: 'HIPAA Ready', color: 'from-purple-500 to-pink-500' }
            ].map((item, i) => (
              <div key={i} className={`group bg-gradient-to-r ${item.color} p-[2px] rounded-xl hover:scale-105 transition-all duration-300`}>
                <div className="bg-slate-900 px-4 sm:px-6 py-2 sm:py-3 rounded-xl backdrop-blur-xl">
                  <div className="flex items-center space-x-2">
                    <item.icon className="w-4 h-4 sm:w-5 sm:h-5 text-white" />
                    <span className="text-sm sm:text-base font-semibold text-white">{item.text}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Stats */}
      <Stats />

      {/* Main Content */}
      <main className="container mx-auto px-4 sm:px-6 py-8 sm:py-12">
        {activeTab === 'demo' && <LiveDemo />}
        {activeTab === 'features' && <Features />}
      </main>

      {/* Footer */}
      <footer className="relative mt-16 sm:mt-24 border-t border-purple-500/20">
        <div className="container mx-auto px-4 sm:px-6 py-8 sm:py-12">
          <div className="flex flex-col items-center space-y-6">
            <div className="flex items-center space-x-3">
              <Shield className="w-6 h-6 sm:w-8 sm:h-8 text-purple-400" />
              <span className="text-xl sm:text-2xl font-bold bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
                DataShield LLM
              </span>
            </div>
            
            <p className="text-gray-400 text-center text-sm sm:text-base max-w-2xl">
              Enterprise-grade privacy protection for AI applications. Built for healthcare, finance, legal, and defense sectors.
            </p>
            
            <div className="flex flex-wrap justify-center gap-4 sm:gap-6 text-sm">
              <a href="#" className="text-gray-400 hover:text-purple-400 transition-colors flex items-center space-x-2">
                <Github className="w-4 h-4" />
                <span className="hidden sm:inline">GitHub</span>
              </a>
              <a href="#" className="text-gray-400 hover:text-purple-400 transition-colors flex items-center space-x-2">
                <BookOpen className="w-4 h-4" />
                <span className="hidden sm:inline">Documentation</span>
              </a>
            </div>
            
            <div className="text-gray-500 text-xs sm:text-sm text-center">
              © {new Date().getFullYear()} DataShield LLM. Built with ❤️ for secure AI.
            </div>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default App
