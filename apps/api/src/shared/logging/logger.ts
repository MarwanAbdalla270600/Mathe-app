import { pino, type Logger } from 'pino';
import type { Env } from '../../config/env.js';

export type { Logger };

export const createLogger = (env: Pick<Env, 'LOG_LEVEL' | 'NODE_ENV'>): Logger =>
  pino({
    level: env.LOG_LEVEL,
    base: { service: 'mmp-api' },
    // Keine personenbezogenen Daten in Logs (DSGVO): sensible Felder werden geschwärzt.
    redact: {
      paths: [
        'req.headers.cookie',
        'req.headers.authorization',
        '*.password',
        '*.email',
        '*.token',
      ],
      censor: '[redacted]',
    },
    ...(env.NODE_ENV === 'development' ? { transport: { target: 'pino-pretty' } } : {}),
  });
