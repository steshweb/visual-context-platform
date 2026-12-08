import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../core/auth/auth.service';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [ReactiveFormsModule],
  template: `
    <div class="auth-heading">
      <h2>Create your account</h2>
      <p>Start building a private visual knowledge base.</p>
    </div>

    <form class="auth-form" [formGroup]="form" (ngSubmit)="submit()" novalidate>
      <label>
        Email
        <input type="email" formControlName="email" autocomplete="email" />
        @if (form.controls.email.touched && form.controls.email.invalid) {
          <span class="field-error">Enter a valid email address.</span>
        }
      </label>

      <label>
        Password
        <span class="password-field">
          <input
            [type]="showPassword() ? 'text' : 'password'"
            formControlName="password"
            autocomplete="new-password"
          />
          <button
            class="password-toggle"
            type="button"
            [attr.aria-label]="showPassword() ? 'Hide password' : 'Show password'"
            (click)="togglePassword()"
          >
            {{ showPassword() ? 'Hide' : 'Show' }}
          </button>
        </span>
        @if (form.controls.password.touched && form.controls.password.invalid) {
          <span class="field-error">Password must be at least 8 characters.</span>
        }
      </label>

      @if (errorMessage()) {
        <p class="form-error" role="alert">{{ errorMessage() }}</p>
      }

      <button class="primary-button" type="submit" [disabled]="isSubmitting()">
        {{ isSubmitting() ? 'Creating account…' : 'Sign up' }}
      </button>
    </form>
  `,
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class RegisterComponent {
  private readonly formBuilder = inject(FormBuilder);
  private readonly authService = inject(AuthService);
  private readonly router = inject(Router);

  readonly form = this.formBuilder.nonNullable.group({
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(8)]],
  });

  readonly errorMessage = signal('');
  readonly isSubmitting = signal(false);
  readonly showPassword = signal(false);

  async submit(): Promise<void> {
    this.form.markAllAsTouched();
    if (this.form.invalid) return;

    this.errorMessage.set('');
    this.isSubmitting.set(true);
    const { email, password } = this.form.getRawValue();

    try {
      await this.authService.register(email, password);
      await this.router.navigateByUrl('/dashboard');
    } catch (error: unknown) {
      this.errorMessage.set(error instanceof Error ? error.message : 'Unable to create account.');
    } finally {
      this.isSubmitting.set(false);
    }
  }

  togglePassword(): void {
    this.showPassword.update((visible) => !visible);
  }
}
