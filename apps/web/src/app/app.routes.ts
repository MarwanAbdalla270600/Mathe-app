import { inject } from '@angular/core';
import { type CanMatchFn, type Routes } from '@angular/router';
import { AuthService } from './core/auth/auth.service';
import { authGuard, guestGuard, learnerGuard, permissionGuard } from './core/auth/guards';

const signedIn: CanMatchFn = async () => {
  const auth = inject(AuthService);
  await auth.ensureLoaded();
  return auth.isAuthenticated();
};

export const routes: Routes = [
  // Startseite: angemeldet → Dashboard, sonst Landingpage
  {
    path: '',
    pathMatch: 'full',
    canMatch: [signedIn],
    canActivate: [learnerGuard],
    title: 'title.dashboard',
    loadComponent: () => import('./features/dashboard/dashboard.page').then((m) => m.DashboardPage),
  },
  {
    path: '',
    pathMatch: 'full',
    title: 'title.home',
    loadComponent: () => import('./features/home/home.page').then((m) => m.HomePage),
  },

  {
    path: 'anmelden',
    title: 'title.login',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/login.page').then((m) => m.LoginPage),
  },
  {
    path: 'registrieren',
    title: 'title.register',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/register.page').then((m) => m.RegisterPage),
  },
  {
    path: 'passwort-vergessen',
    title: 'title.forgot',
    loadComponent: () =>
      import('./features/auth/forgot-password.page').then((m) => m.ForgotPasswordPage),
  },
  {
    path: 'passwort-zuruecksetzen',
    title: 'title.reset',
    loadComponent: () =>
      import('./features/auth/reset-password.page').then((m) => m.ResetPasswordPage),
  },
  {
    path: 'email-bestaetigt',
    title: 'title.verified',
    loadComponent: () =>
      import('./features/auth/email-verified.page').then((m) => m.EmailVerifiedPage),
  },

  {
    path: 'profil/einrichten',
    title: 'title.onboarding',
    canActivate: [authGuard],
    loadComponent: () =>
      import('./features/onboarding/onboarding.page').then((m) => m.OnboardingPage),
  },
  {
    path: 'profil',
    title: 'title.profile',
    canActivate: [authGuard],
    loadComponent: () => import('./features/profile/profile.page').then((m) => m.ProfilePage),
  },

  {
    path: 'ueben',
    title: 'title.practice',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/practice/practice-start.page').then((m) => m.PracticeStartPage),
  },
  {
    path: 'ueben/sitzung/:id',
    title: 'title.session',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/practice/practice-session.page').then((m) => m.PracticeSessionPage),
  },

  {
    path: 'aufgaben',
    title: 'title.pool',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/pool/pool-list.page').then((m) => m.PoolListPage),
  },
  {
    path: 'aufgaben/:id',
    title: 'title.poolTask',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/pool/pool-task.page').then((m) => m.PoolTaskPage),
  },
  {
    path: 'simulation/druck',
    title: 'title.print',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/simulation/print-exam.page').then((m) => m.PrintExamPage),
  },
  {
    path: 'simulation',
    title: 'title.simulations',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/simulation/simulation-list.page').then((m) => m.SimulationListPage),
  },
  {
    path: 'simulation/:id',
    title: 'title.simulation',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/simulation/simulation.page').then((m) => m.SimulationPage),
  },

  {
    path: 'fortschritt',
    title: 'title.progress',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/progress/progress.page').then((m) => m.ProgressPage),
  },
  {
    path: 'lernplan',
    title: 'title.plan',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/progress/study-plan.page').then((m) => m.StudyPlanPage),
  },

  {
    path: 'redaktion',
    title: 'title.editor',
    canActivate: [permissionGuard('content:review')],
    loadComponent: () => import('./features/editor/editor-list.page').then((m) => m.EditorListPage),
  },
  {
    path: 'redaktion/:id',
    title: 'title.editorTask',
    canActivate: [permissionGuard('content:review')],
    loadComponent: () => import('./features/editor/editor-task.page').then((m) => m.EditorTaskPage),
  },

  { path: 'admin', redirectTo: 'admin/konten', pathMatch: 'full' },
  {
    path: 'admin/feedback',
    title: 'title.adminFeedback',
    canActivate: [permissionGuard('users:manage')],
    loadComponent: () =>
      import('./features/admin/admin-feedback.page').then((m) => m.AdminFeedbackPage),
  },
  {
    path: 'admin/konten',
    title: 'title.admin',
    canActivate: [permissionGuard('users:manage')],
    loadComponent: () => import('./features/admin/admin-users.page').then((m) => m.AdminUsersPage),
  },

  {
    path: 'datenschutz',
    title: 'title.privacy',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.PrivacyPage),
  },
  {
    path: 'impressum',
    title: 'title.imprint',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.ImprintPage),
  },
  {
    path: 'barrierefreiheit',
    title: 'title.a11y',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.AccessibilityPage),
  },
  {
    path: 'nutzungsbedingungen',
    title: 'title.terms',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.TermsPage),
  },

  {
    path: '**',
    title: 'title.notFound',
    loadComponent: () => import('./features/not-found.page').then((m) => m.NotFoundPage),
  },
];
