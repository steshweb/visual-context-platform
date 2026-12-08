import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-auth-shell',
  standalone: true,
  imports: [RouterLink, RouterLinkActive, RouterOutlet],
  template: `
    <main class="auth-page">
      <section class="auth-intro">
        <p class="eyebrow">Visual Context Platform</p>
        <h1>Turn image collections into searchable knowledge.</h1>
        <p class="intro-copy">
          Upload visual context once, then return to it whenever you need a clear answer.
        </p>
      </section>

      <section class="auth-card">
        <nav class="auth-tabs" aria-label="Authentication">
          <a
            routerLink="/auth/login"
            routerLinkActive="active"
            [routerLinkActiveOptions]="{ exact: true }"
          >
            Sign in
          </a>
          <a routerLink="/auth/register" routerLinkActive="active"> Sign up </a>
        </nav>
        <router-outlet />
      </section>
    </main>
  `,
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class AuthShellComponent {}
