import { CheckCircle, AlertTriangle, XCircle, HelpCircle } from 'lucide-react';

interface ThesisHealthIndicatorProps {
  status: 'valid' | 'watch' | 'challenged' | 'unknown';
  score?: number;
  size?: 'sm' | 'md' | 'lg';
  showLabel?: boolean;
}

export default function ThesisHealthIndicator({ 
  status, 
  score, 
  size = 'md',
  showLabel = true 
}: ThesisHealthIndicatorProps) {
  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-5 h-5',
    lg: 'w-6 h-6'
  };

  const config = {
    valid: {
      icon: CheckCircle,
      color: 'text-green-500',
      bgColor: 'bg-green-500/10',
      label: 'Valid',
      emoji: '🟢'
    },
    watch: {
      icon: AlertTriangle,
      color: 'text-yellow-500',
      bgColor: 'bg-yellow-500/10',
      label: 'Watch',
      emoji: '🟡'
    },
    challenged: {
      icon: XCircle,
      color: 'text-red-500',
      bgColor: 'bg-red-500/10',
      label: 'Challenged',
      emoji: '🔴'
    },
    unknown: {
      icon: HelpCircle,
      color: 'text-gray-500',
      bgColor: 'bg-gray-500/10',
      label: 'Unknown',
      emoji: '⚪'
    }
  };

  const { icon: Icon, color, bgColor, label, emoji } = config[status];

  return (
    <div className="flex items-center gap-2">
      <div className={`${bgColor} rounded-full p-1.5`}>
        <Icon className={`${sizeClasses[size]} ${color}`} />
      </div>
      {showLabel && (
        <div className="flex items-center gap-1">
          <span className="text-sm font-medium text-white">{label}</span>
          {score !== undefined && (
            <span className="text-xs text-gray-400">({score}/100)</span>
          )}
        </div>
      )}
    </div>
  );
}
