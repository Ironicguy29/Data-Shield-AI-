import { TrendingUp, Shield, Zap } from 'lucide-react'

const Stats = () => {
  const stats = [
    {
      icon: <Shield className="w-8 h-8" />,
      value: "15+",
      label: "Entity Types Detected",
      color: "from-blue-500 to-cyan-500"
    },
    {
      icon: <Zap className="w-8 h-8" />,
      value: "<100ms",
      label: "Average Processing Time",
      color: "from-purple-500 to-pink-500"
    },
    {
      icon: <TrendingUp className="w-8 h-8" />,
      value: "99.9%",
      label: "Detection Accuracy",
      color: "from-green-500 to-emerald-500"
    }
  ]

  return (
    <div className="py-8 sm:py-12 -mt-8">
      <div className="container mx-auto px-4 sm:px-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 sm:gap-8">
          {stats.map((stat, index) => (
            <div
              key={index}
              className="bg-slate-800/50 backdrop-blur-xl border border-purple-500/20 rounded-2xl shadow-2xl p-6 sm:p-8 text-center hover:shadow-purple-500/20 hover:border-purple-500/40 transition-all hover:-translate-y-1"
            >
              <div className={`inline-flex p-3 sm:p-4 rounded-full bg-gradient-to-br ${stat.color} text-white mb-3 sm:mb-4`}>
                {stat.icon}
              </div>
              <div className="text-3xl sm:text-4xl font-bold text-white mb-2">
                {stat.value}
              </div>
              <div className="text-gray-300 font-medium text-sm sm:text-base">
                {stat.label}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Stats
