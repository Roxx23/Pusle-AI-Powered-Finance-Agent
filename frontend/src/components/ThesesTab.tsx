import { useState, useEffect } from 'react';
import { Plus, FileText } from 'lucide-react';
import { thesisApi } from '../services/thesisApi';
import { Thesis } from '../thesis-types';
import ThesisCard from './ThesisCard';
import ThesisEditor from './ThesisEditor';
import LoadingSpinner from './LoadingSpinner';

interface ThesesTabProps {
  portfolioId: number;
}

export default function ThesesTab({ portfolioId }: ThesesTabProps) {
  const [theses, setTheses] = useState<Thesis[]>([]);
  const [loading, setLoading] = useState(true);
  const [showEditor, setShowEditor] = useState(false);
  const [editingThesis, setEditingThesis] = useState<Thesis | null>(null);
  const [newThesisSymbol, setNewThesisSymbol] = useState('');

  useEffect(() => {
    loadTheses();
  }, [portfolioId]);

  const loadTheses = async () => {
    setLoading(true);
    try {
      const data = await thesisApi.listTheses(portfolioId);
      setTheses(data);
    } catch (error) {
      console.error('Failed to load theses:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSaveThesis = async (content: string) => {
    const symbol = editingThesis?.symbol || newThesisSymbol.toUpperCase();
    
    await thesisApi.createOrUpdateThesis(portfolioId, {
      symbol,
      content
    });

    setShowEditor(false);
    setEditingThesis(null);
    setNewThesisSymbol('');
    await loadTheses();
  };

  const handleDeleteThesis = async (symbol: string) => {
    if (!confirm(`Are you sure you want to delete the thesis for ${symbol}?`)) {
      return;
    }

    try {
      await thesisApi.deleteThesis(portfolioId, symbol);
      await loadTheses();
    } catch (error) {
      console.error('Failed to delete thesis:', error);
      alert('Failed to delete thesis. Please try again.');
    }
  };

  const handleEditThesis = (thesis: Thesis) => {
    setEditingThesis(thesis);
    setShowEditor(true);
  };

  const handleNewThesis = () => {
    const symbol = prompt('Enter stock symbol for new thesis:');
    if (symbol) {
      setNewThesisSymbol(symbol.toUpperCase());
      setEditingThesis(null);
      setShowEditor(true);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center py-12">
        <LoadingSpinner />
      </div>
    );
  }

  if (showEditor) {
    return (
      <ThesisEditor
        symbol={editingThesis?.symbol || newThesisSymbol}
        initialContent={editingThesis?.content}
        onSave={handleSaveThesis}
        onCancel={() => {
          setShowEditor(false);
          setEditingThesis(null);
          setNewThesisSymbol('');
        }}
      />
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-white">Investment Theses</h2>
          <p className="text-gray-400 mt-1">
            Document why you invested and track thesis validity over time
          </p>
        </div>
        <button
          onClick={handleNewThesis}
          className="flex items-center gap-2 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
        >
          <Plus className="w-4 h-4" />
          New Thesis
        </button>
      </div>

      {/* Theses List */}
      {theses.length === 0 ? (
        <div className="bg-slate-800 border border-slate-700 rounded-lg p-12 text-center">
          <FileText className="w-12 h-12 text-gray-600 mx-auto mb-4" />
          <h3 className="text-lg font-semibold text-white mb-2">No Investment Theses Yet</h3>
          <p className="text-gray-400 mb-6">
            Start documenting why you invested in each stock. Track your assumptions and get AI-powered validity checks.
          </p>
          <button
            onClick={handleNewThesis}
            className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-primary/90 transition-colors"
          >
            Create Your First Thesis
          </button>
        </div>
      ) : (
        <div className="grid gap-6">
          {theses.map((thesis) => (
            <ThesisCard
              key={thesis.id}
              thesis={thesis}
              onEdit={() => handleEditThesis(thesis)}
              onDelete={() => handleDeleteThesis(thesis.symbol)}
              onCheckHealth={() => thesisApi.checkThesisHealth(portfolioId, thesis.symbol)}
            />
          ))}
        </div>
      )}
    </div>
  );
}
