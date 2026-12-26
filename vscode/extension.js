const vscode = require('vscode');
const preview = require('./route');
exports.activate = context => {
  context.subscriptions.push(vscode.commands.registerCommand('astra.prepare', async () => {
    const ui = vscode.window;
    const request = await ui.showInputBox({title:'Astra AutoRoute · 1/3',prompt:'Describe the task. Leave out private information.',ignoreFocusOut:true});
    if (!request?.trim()) return;
    const mode = await ui.showQuickPick(['Balanced','Economy','Quality'],{title:'2/3 · Choose a profile'});
    if (!mode) return;
    const level = await ui.showQuickPick(['Auto','Low','Medium','High','XHigh','Max','Ultra'],{title:'3/3 · Choose an effort target'});
    if (!level) return;
    let route;
    try { route=preview(request,mode,level); }
    catch (e) { return ui.showWarningMessage(e.message); }
    const tag = level==='Auto' ? '' : '@'+level.toLowerCase()+' ';
    const prompt = '$astra-autoroute '+mode+': '+tag+(level==='Auto'?request.trim():route.task);
    const answer=await ui.showInformationMessage('Local preview · '+route.level+' · '+route.reason,
      {modal:true,detail:prompt+'\n\nCopy this into Codex. The actual level can differ.'}, 'Copy request');
    if(answer==='Copy request') await vscode.env.clipboard.writeText(prompt);
  }));
};
