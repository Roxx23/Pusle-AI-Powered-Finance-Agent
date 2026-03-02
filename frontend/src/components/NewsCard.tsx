import { NewsArticle } from '../types';
import { ExternalLink, Calendar } from 'lucide-react';

interface NewsCardProps {
  article: NewsArticle;
}

export default function NewsCard({ article }: NewsCardProps) {
  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  };

  return (
    <div className="bg-slate-800 border border-slate-700 rounded-lg p-4 hover:border-slate-600 transition-colors">
      <a
        href={article.url}
        target="_blank"
        rel="noopener noreferrer"
        className="block"
      >
        <div className="flex gap-4">
          {article.image_url && (
            <img
              src={article.image_url}
              alt={article.title}
              className="w-24 h-24 object-cover rounded flex-shrink-0"
              onError={(e) => {
                e.currentTarget.style.display = 'none';
              }}
            />
          )}
          <div className="flex-1 min-w-0">
            <h3 className="text-white font-semibold mb-2 line-clamp-2 hover:text-primary transition-colors">
              {article.title}
            </h3>
            {article.description && (
              <p className="text-gray-400 text-sm mb-2 line-clamp-2">{article.description}</p>
            )}
            <div className="flex items-center gap-3 text-xs text-gray-500">
              <span className="font-medium">{article.source}</span>
              <div className="flex items-center gap-1">
                <Calendar className="w-3 h-3" />
                <span>{formatDate(article.published_at)}</span>
              </div>
              <ExternalLink className="w-3 h-3 ml-auto" />
            </div>
          </div>
        </div>
      </a>
    </div>
  );
}
