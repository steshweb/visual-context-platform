import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../core/auth/auth.service';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  template: `
    <main class="dashboard-page">
      <header class="dashboard-header">
        <div class="dashboard-user">
          <span class="dashboard-user-label">Signed in as</span>
          <strong>{{ user()?.email }}</strong>
        </div>
        <button class="secondary-button" type="button" (click)="logout()">Log out</button>
      </header>

      <section class="dashboard-content">
        <p class="eyebrow">Visual Context Platform</p>
        <h1>Your image collections</h1>
        <p class="intro-copy">Collections and image upload will be available here next.</p>
      </section>
    </main>
  `,
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class DashboardComponent {
  private readonly authService = inject(AuthService);
  private readonly router = inject(Router);

  readonly user = this.authService.user;

  async logout(): Promise<void> {
    await this.authService.logout();
    await this.router.navigateByUrl('/auth/login');
  }
}
