import { inject } from '@angular/core';
import { AuthService } from './auth.service';
import type { HttpInterceptorFn } from '@angular/common/http';

export const authInterceptor: HttpInterceptorFn = (request, next) => {
  const authService = inject(AuthService);
  const accessToken = authService.accessToken();
  const headers = accessToken ? { Authorization: `Bearer ${accessToken}` } : undefined;

  return next(
    request.clone({
      ...(headers ? { setHeaders: headers } : {}),
      withCredentials: true,
    }),
  );
};
