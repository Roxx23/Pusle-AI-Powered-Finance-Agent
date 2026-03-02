import { Transaction } from '../portfolio-types';
import { ArrowUpCircle, ArrowDownCircle, Calendar } from 'lucide-react';

interface TransactionListProps {
  transactions: Transaction[];
}

export default function TransactionList({ transactions }: TransactionListProps) {
  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(value);
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  if (transactions.length === 0) {
    return (
      <div className="text-center py-8 text-gray-400">
        No transactions yet. Add your first transaction to get started!
      </div>
    );
  }

  return (
    <div className="space-y-2">
      {transactions.map((transaction) => {
        const isBuy = transaction.transaction_type === 'buy';
        const Icon = isBuy ? ArrowUpCircle : ArrowDownCircle;
        const color = isBuy ? 'text-green-400' : 'text-red-400';

        return (
          <div
            key={transaction.id}
            className="bg-slate-800 border border-slate-700 rounded-lg p-4 flex items-center gap-4"
          >
            <Icon className={`w-8 h-8 ${color} flex-shrink-0`} />
            
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2 mb-1">
                <span className="font-bold text-white">{transaction.symbol}</span>
                <span className={`text-sm font-semibold uppercase ${color}`}>
                  {transaction.transaction_type}
                </span>
              </div>
              <div className="flex items-center gap-2 text-sm text-gray-400">
                <span>{transaction.shares} shares @ {formatCurrency(transaction.price)}</span>
                <span>•</span>
                <div className="flex items-center gap-1">
                  <Calendar className="w-3 h-3" />
                  <span>{formatDate(transaction.date)}</span>
                </div>
              </div>
              {transaction.notes && (
                <p className="text-sm text-gray-500 mt-1 truncate">{transaction.notes}</p>
              )}
            </div>

            <div className="text-right">
              <div className="font-semibold text-white">{formatCurrency(transaction.total)}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
}
