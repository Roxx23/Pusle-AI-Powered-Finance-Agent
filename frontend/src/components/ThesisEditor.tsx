import { useState } from 'react';
import { Save, X, FileText } from 'lucide-react';

interface ThesisEditorProps {
  symbol: string;
  initialContent?: string;
  onSave: (content: string) => Promise<void>;
  onCancel: () => void;
}

export default function ThesisEditor({ symbol, initialContent = '', onSave, onCancel }: ThesisEditorProps) {
  const [content, setContent] = useState(initialContent);
  const [saving, setSaving] = useState(false);

  const handleSave = async () => {
    if (!content.trim()) {
      alert('Please enter your investment thesis');
      return;
    }

    setSaving(true);
    try {
      await onSave(content);
    } catch (error) {
      console.error('Failed to save thesis:', error);
      alert('Failed to save thesis. Please try again.');
    } finally {
      setSaving(false);
    }
  };

  const template = `# ${symbol} Investment Thesis

## Bull Case
- Why are you bullish on this stock?
- What are the key growth drivers?
- What competitive advantages does it have?

## Key Assumptions
- What needs to happen for your thesis to work?
- Revenue/earnings growth expectations
- Market share assumptions

## Risks to Watch
- What could go wrong?
- Competition, regulation, macro factors
- Thesis invalidation signals
`;

  return (
    <div className="bg-slate-800 border border-slate-700 rounded-lg p-6">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <FileText className="w-5 h-5 text-primary" />
          <h3 className="text-lg font-semibold text-white">
            {initialContent ? 'Edit' : 'Create'} Investment Thesis for {symbol}
          </h3>
        </div>
        <button
          onClick={onCancel}
          className="text-gray-400 hover:text-white transition-colors"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      <div className="mb-4">
        <div className="flex items-center justify-between mb-2">
          <label className="text-sm text-gray-400">
            Investment Thesis (Markdown supported)
          </label>
          {!initialContent && (
            <button
              onClick={() => setContent(template)}
              className="text-xs text-primary hover:text-primary/80 transition-colors"
            >
              Use Template
            </button>
          )}
        </div>
        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          autoFocus
          className="w-full h-96 px-4 py-3 bg-slate-900 border border-slate-700 rounded-lg text-white placeholder-gray-500 focus:outline-none focus:border-primary resize-none font-mono text-sm"
          placeholder={`Enter your investment thesis for ${symbol}...

Why did you invest? What are the key drivers? What could go wrong?

You can use markdown formatting:
# Headings
- Bullet points
**Bold text**`}
        />
        <div className="text-xs text-gray-500 mt-1">
          {content.length} characters
        </div>
      </div>

      <div className="flex justify-end gap-3">
        <button
          onClick={onCancel}
          className="px-4 py-2 text-gray-400 hover:text-white transition-colors"
          disabled={saving}
        >
          Cancel
        </button>
        <button
          onClick={handleSave}
          disabled={saving || !content.trim()}
          className="flex items-center gap-2 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <Save className="w-4 h-4" />
          {saving ? 'Saving...' : 'Save Thesis'}
        </button>
      </div>
    </div>
  );
}
