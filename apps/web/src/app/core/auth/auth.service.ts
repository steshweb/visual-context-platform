import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { firstValueFrom } from 'rxjs';
import type { AuthResponse, AuthUser } from './auth.models';

const API_BASE_URL = 'http://localhost:8000';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly accessTokenState = signal<string | null>(null);
  private readonly userState = signal<AuthUser | null>(null);
  private readonly loadingState = signal(true);
  private initializationPromise: Promise<void> | null = null;

  readonly accessToken = this.accessTokenState.asReadonly();
  readonly user = this.userState.asReadonly();
  readonly isLoading = this.loadingState.asReadonly();

  private readonly http = inject<HttpClient>(HttpClient);

  async initialize(): Promise<void> {
    if (this.initializationPromise) return this.initializationPromise;

    this.initializationPromise = this.loadInitialSession();
    return this.initializationPromise;
  }

  private async loadInitialSession(): Promise<void> {
    try {
      const result = await firstValueFrom(
        this.http.post<AuthResponse>(`${API_BASE_URL}/auth/refresh`, {}),
      );
      this.setSession(result);
    } catch {
      this.clearSession();
    } finally {
      this.loadingState.set(false);
    }
  }

  async register(email: string, password: string): Promise<void> {
    const result = await this.requestAuth('/auth/register', email, password);
    this.setSession(result);
  }

  async login(email: string, password: string): Promise<void> {
    const result = await this.requestAuth('/auth/login', email, password);
    this.setSession(result);
  }

  async refresh(): Promise<void> {
    const result = await firstValueFrom(
      this.http.post<AuthResponse>(`${API_BASE_URL}/auth/refresh`, {}),
    );
    this.setSession(result);
  }

  async logout(): Promise<void> {
    try {
      await firstValueFrom(this.http.post<void>(`${API_BASE_URL}/auth/logout`, {}));
    } finally {
      this.clearSession();
    }
  }

  private async requestAuth(path: string, email: string, password: string): Promise<AuthResponse> {
    try {
      return await firstValueFrom(
        this.http.post<AuthResponse>(`${API_BASE_URL}${path}`, { email, password }),
      );
    } catch (error: unknown) {
      throw new Error(this.getErrorMessage(error));
    }
  }

  private setSession(result: AuthResponse): void {
    this.accessTokenState.set(result.tokens.access_token);
    this.userState.set(result.user);
  }

  private clearSession(): void {
    this.accessTokenState.set(null);
    this.userState.set(null);
  }

  private getErrorMessage(error: unknown): string {
    if (error instanceof HttpErrorResponse) {
      const detail = error.error?.detail;
      if (typeof detail === 'string') return detail;
    }

    return 'Something went wrong. Please try again.';
  }
}
