<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8" /><title>团体保单查询</title></head>
<body>
  <h1>团体保单查询</h1>
  <div id="policyGrid"></div>
  <script src="/js/policyQuery.js"></script>
  <script>
    window.currentUser = { orgCode: "ORG_A", name: "机构A业务员" };
    PolicyQueryPage.init();
  </script>
</body>
</html>
