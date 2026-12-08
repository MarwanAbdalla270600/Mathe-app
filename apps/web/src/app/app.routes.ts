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
    title: 'Übersicht · MatheMaturaPilot',
    loadComponent: () => import('./features/dashboard/dashboard.page').then((m) => m.DashboardPage),
  },
  {
    path: '',
    pathMatch: 'full',
    title: 'MatheMaturaPilot',
    loadComponent: () => import('./features/home/home.page').then((m) => m.HomePage),
  },

  {
    path: 'anmelden',
    title: 'Anmelden',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/login.page').then((m) => m.LoginPage),
  },
  {
    path: 'registrieren',
    title: 'Registrieren',
    canActivate: [guestGuard],
    loadComponent: () => import('./features/auth/register.page').then((m) => m.RegisterPage),
  },
  {
    path: 'passwort-vergessen',
    title: 'Passwort vergessen',
    loadComponent: () =>
      import('./features/auth/forgot-password.page').then((m) => m.ForgotPasswordPage),
  },
  {
    path: 'passwort-zuruecksetzen',
    title: 'Neues Passwort',
    loadComponent: () =>
      import('./features/auth/reset-password.page').then((m) => m.ResetPasswordPage),
  },
  {
    path: 'email-bestaetigt',
    title: 'E-Mail bestätigt',
    loadComponent: () =>
      import('./features/auth/email-verified.page').then((m) => m.EmailVerifiedPage),
  },
  {
    path: 'zustimmung',
    title: 'Zustimmung',
    loadComponent: () =>
      import('./features/onboarding/guardian-consent.page').then((m) => m.GuardianConsentPage),
  },

  {
    path: 'profil/einrichten',
    title: 'Profil einrichten',
    canActivate: [authGuard],
    loadComponent: () =>
      import('./features/onboarding/onboarding.page').then((m) => m.OnboardingPage),
  },
  {
    path: 'profil',
    title: 'Profil',
    canActivate: [authGuard],
    loadComponent: () => import('./features/profile/profile.page').then((m) => m.ProfilePage),
  },

  {
    path: 'lernen',
    title: 'Lernen',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/learn/learn.page').then((m) => m.LearnPage),
  },

  {
    path: 'ueben',
    title: 'Üben',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/practice/practice-start.page').then((m) => m.PracticeStartPage),
  },
  {
    path: 'ueben/sitzung/:id',
    title: 'Übung',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/practice/practice-session.page').then((m) => m.PracticeSessionPage),
  },

  {
    path: 'simulation',
    title: 'Prüfungssimulation',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/simulation/simulation-list.page').then((m) => m.SimulationListPage),
  },
  {
    path: 'simulation/:id',
    title: 'Simulation',
    canActivate: [learnerGuard],
    loadComponent: () =>
      import('./features/simulation/simulation.page').then((m) => m.SimulationPage),
  },

  {
    path: 'fortschritt',
    title: 'Fortschritt',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/progress/progress.page').then((m) => m.ProgressPage),
  },
  {
    path: 'lernplan',
    title: 'Lernplan',
    canActivate: [learnerGuard],
    loadComponent: () => import('./features/progress/study-plan.page').then((m) => m.StudyPlanPage),
  },

  {
    path: 'klassen',
    title: 'Klassen',
    canActivate: [authGuard],
    loadComponent: () => import('./features/classes/classes.page').then((m) => m.ClassesPage),
  },
  {
    path: 'klassen/:id',
    title: 'Klasse',
    canActivate: [permissionGuard('classroom:manage')],
    loadComponent: () =>
      import('./features/classes/class-detail.page').then((m) => m.ClassDetailPage),
  },
  {
    path: 'redaktion',
    title: 'Redaktion',
    canActivate: [permissionGuard('content:review')],
    loadComponent: () => import('./features/editor/editor-list.page').then((m) => m.EditorListPage),
  },
  {
    path: 'redaktion/:id',
    title: 'Aufgabe prüfen',
    canActivate: [permissionGuard('content:review')],
    loadComponent: () => import('./features/editor/editor-task.page').then((m) => m.EditorTaskPage),
  },

  {
    path: 'datenschutz',
    title: 'Datenschutz',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.PrivacyPage),
  },
  {
    path: 'impressum',
    title: 'Impressum',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.ImprintPage),
  },
  {
    path: 'barrierefreiheit',
    title: 'Barrierefreiheit',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.AccessibilityPage),
  },
  {
    path: 'nutzungsbedingungen',
    title: 'Nutzungsbedingungen',
    loadComponent: () => import('./features/legal/legal.pages').then((m) => m.TermsPage),
  },

  {
    path: '**',
    title: 'Seite nicht gefunden',
    loadComponent: () => import('./features/not-found.page').then((m) => m.NotFoundPage),
  },
];
