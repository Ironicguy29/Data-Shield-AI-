import { useState } from 'react'
import { Send, Shield, AlertCircle, CheckCircle2, Eye, EyeOff } from 'lucide-react'
import axios from 'axios'

const LiveDemo = () => {
  const [input, setInput] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [showOriginal, setShowOriginal] = useState(true)

  const examplePrompts = [
    {
      title: "Healthcare",
      text: "Patient John Smith, SSN 123-45-6789, needs medication. Email: patient@hospital.com, Phone: 555-123-4567"
    },
    {
      title: "Finance",
      text: "Process payment for card 4532-1234-5678-9010, email alice@company.com, account 9876543210"
    },
    {
      title: "Personal Info",
      text: "My name is Sarah Johnson, email sarah@example.com, phone 555-987-6543, living at 123 Main St"
    }
  ]

  const handleAnalyze = async () => {
    if (!input.trim()) return

    setLoading(true)
    try {
      const response = await axios.post('http://localhost:8000/api/v1/analyze', null, {
        params: { text: input }
      })
      setResult(response.data)
    } catch (error) {
      console.error('Error:', error)
      setResult({
        error: true,
        message: 'Failed to connect to backend. Make sure the server is running on port 8000.'
      })
    } finally {
      setLoading(false)
    }
  }

  const getRiskColor = (level) => {
    switch(level) {
      case 'low': return 'text-green-600 bg-green-50'
      case 'medium': return 'text-yellow-600 bg-yellow-50'
      case 'high': return 'text-red-600 bg-red-50'
      default: return 'text-gray-600 bg-gray-50'
    }
  }

  const getRiskColorDark = (level) => {
    switch(level) {
      case 'low': return 'text-green-400 bg-green-500/20 border-green-400/30'
      case 'medium': return 'text-yellow-400 bg-yellow-500/20 border-yellow-400/30'
      case 'high': return 'text-red-400 bg-red-500/20 border-red-400/30'
      default: return 'text-gray-400 bg-gray-500/20 border-gray-400/30'
    }
  }

  return (
    <div className="space-y-6 sm:space-y-8">
      {/* Title */}
      <div className="text-center">
        <h2 className="text-3xl sm:text-5xl font-black mb-3 sm:mb-4 bg-gradient-to-r from-white via-purple-200 to-pink-200 bg-clip-text text-transparent">
          Try It Live
        </h2>
        <p className="text-gray-300 text-base sm:text-lg px-4">
          Watch DataShield detect and protect sensitive data in real-time
        </p>
      </div>

      {/* Example Prompts */}
      <div className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl p-4 sm:p-8 shadow-2xl">
        <h3 className="text-base sm:text-lg font-bold mb-4 text-white flex items-center">
          <span className="text-purple-400 mr-2">⚡</span>
          Quick Examples
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3 sm:gap-4">
          {examplePrompts.map((example, index) => (
            <button
              key={index}
              onClick={() => setInput(example.text)}
              className="group p-4 border-2 border-purple-500/20 rounded-xl hover:border-purple-500 hover:bg-purple-500/10 transition-all text-left"
            >
              <div className="font-semibold text-purple-400 mb-2 group-hover:text-purple-300 text-sm sm:text-base">
                {example.title}
              </div>
              <div className="text-xs sm:text-sm text-gray-400 line-clamp-2">
                {example.text}
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Input Area */}
            {/* Input Section */}
      <div className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl p-6 sm:p-8 shadow-2xl">
        <label className="block text-base sm:text-lg font-bold mb-4 text-white">
          Enter your prompt
        </label>
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type a message containing personal information..."
          rows={5}
          className="w-full px-4 sm:px-6 py-3 sm:py-4 bg-slate-900/80 border border-purple-500/30 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent transition-all text-sm sm:text-base"
        />
        
        <button
          onClick={handleAnalyze}
          disabled={loading || !input.trim()}
          className="mt-4 sm:mt-6 w-full sm:w-auto px-8 sm:px-12 py-3 sm:py-4 bg-gradient-to-r from-purple-500 to-pink-500 rounded-xl font-bold text-white disabled:opacity-50 disabled:cursor-not-allowed hover:shadow-xl hover:shadow-purple-500/50 transform hover:scale-[1.02] transition-all text-sm sm:text-base"
        >
          {loading ? (
            <span className="flex items-center justify-center">
              <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Analyzing...
            </span>
          ) : (
            '🛡️ Analyze & Protect'
          )}
        </button>
      </div>

      {/* Results */}
      {result && !result.error && (
        <div className="space-y-6 sm:space-y-8 animate-fadeIn">
          {/* Risk Assessment */}
          <div className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl p-6 sm:p-8 shadow-2xl">
            <h3 className="text-xl sm:text-2xl font-bold mb-6 text-white">
              🎯 Risk Assessment
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 sm:gap-6">
              <div className="bg-gradient-to-br from-blue-500/20 to-blue-600/20 border border-blue-400/30 p-6 rounded-xl">
                <div className="text-3xl sm:text-4xl font-bold text-blue-400">
                  {result.entities_found?.length || 0}
                </div>
                <div className="text-blue-300 font-medium mt-2 text-sm sm:text-base">
                  Sensitive Entities Detected
                </div>
              </div>
              <div className={`p-6 rounded-xl border ${getRiskColorDark(result.risk_level)}`}>
                <div className="text-3xl sm:text-4xl font-bold uppercase">
                  {result.risk_level || 'Unknown'}
                </div>
                <div className="font-medium mt-2 text-sm sm:text-base">
                  Risk Level
                </div>
              </div>
              <div className="bg-gradient-to-br from-green-500/20 to-green-600/20 border border-green-400/30 p-6 rounded-xl">
                <div className="flex items-center space-x-2">
                  <CheckCircle2 className="w-6 h-6 sm:w-8 sm:h-8 text-green-400" />
                  <div className="text-base sm:text-lg font-bold text-green-400">
                    Protected
                  </div>
                </div>
                <div className="text-green-300 font-medium mt-2 text-sm sm:text-base">
                  Ready for AI Processing
                </div>
              </div>
            </div>
          </div>

          {/* Before & After */}
          <div className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl p-6 sm:p-8 shadow-2xl">
            <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between mb-6 gap-4">
              <h3 className="text-xl sm:text-2xl font-bold text-white">
                🔒 Before & After Protection
              </h3>
              <button
                onClick={() => setShowOriginal(!showOriginal)}
                className="flex items-center space-x-2 px-4 py-2 bg-slate-700/50 hover:bg-slate-700 border border-purple-500/30 rounded-lg transition-all"
              >
                {showOriginal ? <EyeOff className="w-4 h-4 text-purple-400" /> : <Eye className="w-4 h-4 text-purple-400" />}
                <span className="text-sm font-medium text-white">
                  {showOriginal ? 'Hide' : 'Show'} Original
                </span>
              </button>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
              {showOriginal && (
                <div className="space-y-3">
                  <div className="flex items-center space-x-2 text-red-400">
                    <AlertCircle className="w-5 h-5" />
                    <span className="font-semibold text-sm sm:text-base">BEFORE (Exposed)</span>
                  </div>
                  <div className="p-4 sm:p-6 bg-red-500/10 border-2 border-red-500/30 rounded-lg">
                    <pre className="text-xs sm:text-sm text-gray-300 whitespace-pre-wrap font-mono">
                      {input}
                    </pre>
                  </div>
                </div>
              )}

              <div className={`space-y-3 ${!showOriginal ? 'lg:col-span-2' : ''}`}>
                <div className="flex items-center space-x-2 text-green-400">
                  <CheckCircle2 className="w-5 h-5" />
                  <span className="font-semibold text-sm sm:text-base">AFTER (Protected)</span>
                </div>
                <div className="p-4 sm:p-6 bg-green-500/10 border-2 border-green-500/30 rounded-lg">
                  <pre className="text-xs sm:text-sm text-gray-300 whitespace-pre-wrap font-mono">
                    {result.masked_text}
                  </pre>
                </div>
              </div>
            </div>
          </div>

          {/* Detected Entities */}
          {result.entities_found && result.entities_found.length > 0 && (
            <div className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl p-6 sm:p-8 shadow-2xl">
              <h3 className="text-xl sm:text-2xl font-bold mb-6 text-white">
                🔍 Detected Sensitive Data
              </h3>
              <div className="space-y-3">
                {result.entities_found.map((entity, index) => (
                  <div
                    key={index}
                    className="flex flex-col sm:flex-row items-start sm:items-center justify-between p-4 bg-gradient-to-r from-purple-500/10 to-pink-500/10 rounded-lg border border-purple-500/30 hover:border-purple-500/50 transition-all gap-3"
                  >
                    <div className="flex items-center space-x-3 sm:space-x-4 flex-wrap gap-2">
                      <div className="bg-purple-500 text-white px-3 py-1 rounded-full text-xs sm:text-sm font-semibold">
                        {entity.entity_type}
                      </div>
                      <div className="text-gray-300 font-mono text-sm sm:text-base">
                        {showOriginal ? entity.text : '••••••••'}
                      </div>
                    </div>
                    <div className="flex items-center space-x-2 ml-7 sm:ml-0">
                      <div className="text-sm text-gray-500">→</div>
                      <div className="bg-green-500 text-white px-3 py-1 rounded-full text-xs sm:text-sm font-semibold">
                        {entity.masked_value}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* Error Message */}
      {result && result.error && (
        <div className="bg-red-500/10 border-2 border-red-500/30 rounded-2xl p-6 sm:p-8 backdrop-blur-xl">
          <div className="flex items-center space-x-3 text-red-400 mb-4">
            <AlertCircle className="w-6 h-6 sm:w-8 sm:h-8" />
            <h3 className="text-lg sm:text-xl font-bold">Connection Error</h3>
          </div>
          <p className="text-red-300 mb-4 text-sm sm:text-base">{result.message}</p>
          <div className="bg-slate-900/50 p-4 rounded-lg border border-red-500/20">
            <p className="font-semibold mb-2 text-white text-sm sm:text-base">To fix this:</p>
            <ol className="list-decimal list-inside space-y-1 text-xs sm:text-sm text-gray-300">
              <li>Open a terminal</li>
              <li>Navigate to: <code className="bg-slate-800 px-2 py-1 rounded text-purple-400">/Users/sohammmm/test</code></li>
              <li>Run: <code className="bg-slate-800 px-2 py-1 rounded text-purple-400">python3 backend/main.py</code></li>
              <li>Refresh this page</li>
            </ol>
          </div>
        </div>
      )}
    </div>
  )
}

export default LiveDemo
