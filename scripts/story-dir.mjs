// The repo's root and the folder of a story, for the scripts that take a story's id.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

// the story's folder, or null where content/ holds no such story
export const storyDir = story => {
  const dir = path.join(root, 'content', String(story));
  return fs.existsSync(path.join(dir, 'story.yaml')) ? dir : null;
};
