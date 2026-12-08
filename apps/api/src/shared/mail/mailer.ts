import nodemailer from 'nodemailer';
import type { Logger } from '../logging/logger.js';

export interface MailMessage {
  readonly to: string;
  readonly subject: string;
  readonly text: string;
  readonly html: string;
}

/** Port für E-Mail-Versand (Adapter: SMTP; in Tests: In-Memory). */
export interface Mailer {
  send(message: MailMessage): Promise<void>;
}

export const createSmtpMailer = (
  config: {
    host: string;
    port: number;
    user?: string | undefined;
    password?: string | undefined;
    from: string;
  },
  logger: Logger,
): Mailer => {
  const transport = nodemailer.createTransport({
    host: config.host,
    port: config.port,
    secure: config.port === 465,
    ...(config.user ? { auth: { user: config.user, pass: config.password } } : {}),
  });
  return {
    async send(message) {
      await transport.sendMail({ from: config.from, ...message });
      logger.info({ subject: message.subject }, 'E-Mail versendet');
    },
  };
};

export const createMemoryMailer = (): Mailer & { readonly sent: MailMessage[] } => {
  const sent: MailMessage[] = [];
  return { sent, send: async (m) => void sent.push(m) };
};
