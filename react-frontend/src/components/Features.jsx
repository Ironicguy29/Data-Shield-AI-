import { Shield, Lock, Eye, Database, Zap, CheckCircle, Code, Users, Clock } from 'lucide-react'

function Features() {
  const features = [
    {
      icon: Shield,
      title: 'Context-Aware Detection',
      description: 'Advanced pattern matching detects PII, PHI, and financial data across 12+ entity types with ML-powered accuracy',
      iconBg: 'bg-blue-500/10',
      iconColor: 'text-blue-400'
    },
    {
      icon: Lock,
      title: 'AES-256 Encryption',
      description: 'Military-grade encryption protects data at rest and in transit with secure key management and HSM integration',
      iconBg: 'bg-purple-500/10',
      iconColor: 'text-purple-400'
    },
    {
      icon: Eye,
      title: 'Output Filtering',
      description: 'Real-time scanning prevents sensitive data leakage in LLM responses with intelligent risk scoring algorithms',
      iconBg: 'bg-green-500/10',
      iconColor: 'text-green-400'
    },
    {
      icon: Database,
      title: 'Encrypted Audit Logs',
      description: 'Comprehensive logging with encryption and RBAC for compliance, forensics, and regulatory requirements',
      iconBg: 'bg-orange-500/10',
      iconColor: 'text-orange-400'
    },
    {
      icon: Zap,
      title: 'Real-time Processing',
      description: 'Sub-100ms latency ensures seamless integration without impacting user experience or application performance',
      iconBg: 'bg-yellow-500/10',
      iconColor: 'text-yellow-400'
    },
    {
      icon: CheckCircle,
      title: 'Production Ready',
      description: 'Battle-tested in healthcare, finance, and defense with 99.99% uptime SLA and enterprise support',
      iconBg: 'bg-indigo-500/10',
      iconColor: 'text-indigo-400'
    }
  ]

  const detectionTypes = [
    { name: "Email Addresses", icon: "📧" },
    { name: "Phone Numbers", icon: "📱" },
    { name: "Social Security", icon: "🆔" },
    { name: "Credit Cards", icon: "💳" },
    { name: "IP Addresses", icon: "🌐" },
    { name: "Names & PII", icon: "👤" },
    { name: "Medical Records", icon: "🏥" },
    { name: "Financial Data", icon: "💰" },
    { name: "API Keys", icon: "🔑" },
    { name: "Passwords", icon: "🔒" },
    { name: "Addresses", icon: "📍" },
    { name: "Custom Patterns", icon: "⚙️" }
  ]

  const technicalSpecs = [
    { icon: Zap, label: "Latency", value: "<100ms", color: "text-yellow-400" },
    { icon: Users, label: "Concurrent Users", value: "10,000+", color: "text-blue-400" },
    { icon: Code, label: "API Calls/sec", value: "5,000+", color: "text-purple-400" },
    { icon: Clock, label: "Uptime SLA", value: "99.99%", color: "text-green-400" }
  ]

  const industries = [
    { 
      emoji: "🏥", 
      title: "Healthcare", 
      desc: "HIPAA-compliant AI assistants protecting patient data and PHI",
      compliance: "HIPAA • HITECH"
    },
    { 
      emoji: "💰", 
      title: "Financial Services", 
      desc: "PCI-DSS compliant transaction processing and customer data protection",
      compliance: "PCI-DSS • SOC 2"
    },
    { 
      emoji: "⚖️", 
      title: "Legal & Compliance", 
      desc: "Attorney-client privilege protection with full audit trails",
      compliance: "GDPR • CCPA"
    },
    { 
      emoji: "🎖️", 
      title: "Defense & Gov", 
      desc: "Classified information handling with government-grade security",
      compliance: "FedRAMP • NIST"
    }
  ]

  return (
    <div className="space-y-16 sm:space-y-24">
      <div>
        <div className="text-center mb-12">
          <h2 className="text-4xl sm:text-5xl lg:text-6xl font-black mb-4 bg-gradient-to-r from-white via-purple-200 to-pink-200 bg-clip-text text-transparent">
            Enterprise Features
          </h2>
          <p className="text-gray-300 text-lg sm:text-xl max-w-3xl mx-auto px-4">
            Built for production workloads with enterprise-grade security and compliance
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8">
          {features.map((feature, index) => {
            const Icon = feature.icon
            return (
              <div
                key={index}
                className="group relative bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-2xl p-8 shadow-xl hover:shadow-2xl hover:shadow-purple-500/10 transition-all duration-500 hover:-translate-y-1"
              >
                <div className="absolute inset-0 bg-gradient-to-br from-purple-500/5 to-pink-500/5 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                
                <div className="relative">
                  <div className={`inline-flex p-4 rounded-xl ${feature.iconBg} mb-6 group-hover:scale-110 transition-transform duration-300`}>
                    <Icon className={`w-7 h-7 ${feature.iconColor}`} />
                  </div>
                  
                  <h3 className="text-2xl font-bold text-white mb-3 group-hover:text-purple-300 transition-colors">
                    {feature.title}
                  </h3>
                  
                  <p className="text-gray-400 leading-relaxed text-base group-hover:text-gray-300 transition-colors">
                    {feature.description}
                  </p>
                </div>
              </div>
            )
          })}
        </div>
      </div>

      <div className="relative">
        <div className="absolute inset-0 bg-gradient-to-r from-purple-600/10 to-pink-600/10 rounded-3xl blur-3xl"></div>
        <div className="relative bg-slate-800/60 backdrop-blur-2xl border border-slate-700/50 rounded-2xl p-8 sm:p-12">
          <h3 className="text-3xl sm:text-4xl font-bold text-center mb-10 bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
            Performance at Scale
          </h3>
          
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
            {technicalSpecs.map((spec, index) => {
              const Icon = spec.icon
              return (
                <div key={index} className="text-center">
                  <div className="inline-flex p-4 bg-slate-900/50 rounded-2xl mb-4 border border-slate-700/50">
                    <Icon className={`w-8 h-8 ${spec.color}`} />
                  </div>
                  <div className="text-3xl sm:text-4xl font-black text-white mb-2">{spec.value}</div>
                  <div className="text-gray-400 text-sm font-medium">{spec.label}</div>
                </div>
              )
            })}
          </div>
        </div>
      </div>

      <div>
        <div className="text-center mb-10">
          <h3 className="text-3xl sm:text-4xl font-bold text-white mb-3">
            Comprehensive Detection
          </h3>
          <p className="text-gray-400 text-lg">12+ entity types detected automatically</p>
        </div>
        
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4">
          {detectionTypes.map((type, index) => (
            <div
              key={index}
              className="group bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-xl p-5 hover:border-purple-500/50 hover:bg-slate-800/60 transition-all duration-300 hover:-translate-y-1"
            >
              <div className="flex items-center space-x-3">
                <span className="text-2xl">{type.icon}</span>
                <div className="flex-1">
                  <div className="text-white font-semibold text-sm group-hover:text-purple-300 transition-colors">
                    {type.name}
                  </div>
                </div>
                <CheckCircle className="w-5 h-5 text-green-400 opacity-0 group-hover:opacity-100 transition-opacity" />
              </div>
            </div>
          ))}
        </div>
      </div>

      <div>
        <div className="text-center mb-12">
          <h3 className="text-3xl sm:text-4xl font-bold mb-3 bg-gradient-to-r from-white via-purple-200 to-pink-200 bg-clip-text text-transparent">
            Trusted by Industry Leaders
          </h3>
          <p className="text-gray-400 text-lg">Compliance-ready for regulated industries</p>
        </div>
        
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {industries.map((industry, index) => (
            <div
              key={index}
              className="group relative bg-slate-800/40 backdrop-blur-xl border border-slate-700/50 rounded-2xl p-8 text-center hover:border-purple-500/50 hover:shadow-2xl hover:shadow-purple-500/10 transition-all duration-500 hover:-translate-y-2"
            >
              <div className="absolute inset-0 bg-gradient-to-br from-purple-500/0 to-pink-500/0 group-hover:from-purple-500/10 group-hover:to-pink-500/10 rounded-2xl transition-all duration-500"></div>
              
              <div className="relative">
                <div className="text-6xl mb-5 transform group-hover:scale-110 transition-transform duration-300">
                  {industry.emoji}
                </div>
                <h4 className="text-xl font-bold text-white mb-3 group-hover:text-purple-300 transition-colors">
                  {industry.title}
                </h4>
                <p className="text-gray-400 text-sm mb-4 leading-relaxed group-hover:text-gray-300 transition-colors">
                  {industry.desc}
                </p>
                <div className="inline-flex items-center space-x-2 bg-purple-500/10 border border-purple-500/30 rounded-full px-4 py-1.5">
                  <CheckCircle className="w-4 h-4 text-green-400" />
                  <span className="text-xs font-medium text-purple-300">{industry.compliance}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Features
