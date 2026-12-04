import { ChangeDetectionStrategy, Component } from '@angular/core';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `
    <main class="shell">
      <p class="eyebrow">Visual Context Platform</p>
      <h1>Visual knowledge for your image collections.</h1>
      <p class="intro">
        The Angular application foundation is ready for authentication, collections, image
        processing, and grounded chat.
      </p>
    </main>
  `,
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class AppComponent {}
