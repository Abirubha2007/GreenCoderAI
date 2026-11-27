/**
 * proofReportStore.ts
 *
 * Lightweight in-memory store that passes the latest ProofReport from
 * GreenDiffPage → ProofReportPage within the same browser session.
 *
 * No localStorage is used to avoid persisting stale reports across reloads.
 * The store is intentionally simple: one listener, one report.
 */
import type { ProofReport } from '@/types/api';

const STORAGE_KEY = 'greencoder_last_proof_report';
const LEGACY_STORAGE_KEY = 'recodex_last_proof_report';

type Listener = (report: ProofReport | null) => void;

let current: ProofReport | null = null;
try {
  const saved = typeof sessionStorage !== 'undefined'
    ? (sessionStorage.getItem(STORAGE_KEY) || sessionStorage.getItem(LEGACY_STORAGE_KEY))
    : null;
  if (saved) current = JSON.parse(saved);
} catch {}

const listeners = new Set<Listener>();

export const proofReportStore = {
  get(): ProofReport | null {
    if (!current && typeof sessionStorage !== 'undefined') {
      try {
        const saved = sessionStorage.getItem(STORAGE_KEY) || sessionStorage.getItem(LEGACY_STORAGE_KEY);
        if (saved) current = JSON.parse(saved);
      } catch {}
    }
    return current;
  },

  set(report: ProofReport | null): void {
    current = report;
    try {
      if (typeof sessionStorage !== 'undefined') {
        if (report) sessionStorage.setItem(STORAGE_KEY, JSON.stringify(report));
        else sessionStorage.removeItem(STORAGE_KEY);
      }
    } catch {}
    listeners.forEach(l => l(report));
  },

  subscribe(listener: Listener): () => void {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
};
