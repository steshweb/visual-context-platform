import { spawnSync } from 'node:child_process';

const message = process.argv.slice(2).join(' ').trim();

if (!message) {
  console.error('Usage: pnpm db:revision "migration message"');
  process.exit(1);
}

const result = spawnSync('.venv/bin/alembic', ['revision', '--autogenerate', '-m', message], {
  stdio: 'inherit',
});

process.exit(result.status ?? 1);
