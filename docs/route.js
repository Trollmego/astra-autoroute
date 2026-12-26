// Local illustration only. No network requests or model calls.
function preview(request, mode = 'Balanced', override = 'Auto') {
  const text = request.trim();
  const levels = ['Low','Medium','High','XHigh','Max','Ultra'];
  const tag = text.match(/^@(low|medium|high|xhigh|max|ultra)\b/i);
  const manual = override !== 'Auto' ? override : tag && levels.find(x => x.toLowerCase() === tag[1].toLowerCase());
  const task = text.replace(/^@(?:low|medium|high|xhigh|max|ultra)\b\s*/i,'');
  if (!task) throw Error('Add a request first.');
  const vague = /^(?:fix|improve|update|change)(?: it| this)?[.!?]*$/i.test(task);
  const risk = /payment|double charge|data loss|security|production|rollback|migration|race condition|corrupt|delete/i.test(task);
  const many = /across systems|distributed|multi.region|cross.system|microservices/i.test(task);
  const easy = /typo|spelling|explain|rename|translate|capitaliz/i.test(task);
  const routine = /implement|export|build|add|create|test|automate|debug/i.test(task);
  let rank = many ? 3 : risk ? 2 : easy && !routine ? 0 : 1;
  if (mode === 'Economy' && easy && routine && !risk && !many && /only a typo|only explain/i.test(task)) rank=0;
  if (mode === 'Quality' && !many && !risk && rank===1 && /database|overwrite|restore/i.test(task)) rank=2;
  const keep = task.split(/(?<=[.!?])\s+|,\s*|\s+but\s+/i)
    .filter(s=>/\b(keep|only|without|unchanged|must|don't|don’t|do not|no edits|never|except|preserve)\b/i.test(s));
  const confidence = vague ? 'Low' : manual || risk || many || easy ? 'High' : 'Medium';
  const reason = manual ? 'You chose the level.' : vague ? 'What should change, and where?' :
    many ? 'Several systems need to work together.' : rank>=2 ? 'A mistake could be hard to undo.' :
    rank===0 ? 'A small change is easy to check.' : 'Plan the work and check the result.';
  return {level: manual || (vague ? 'Clarify' : levels[rank]), confidence, reason, keep, task};
}
if (typeof module !== 'undefined') module.exports = preview;
