(function (window, $) {
  "use strict";
  var policyQuery = {
    init: function () {
      $("#policyGrid").kendoGrid({
        dataSource: {
          transport: {
            read: {
              url: "/api/policy/query",
              type: "POST",
              contentType: "application/json"
            },
            parameterMap: function (data, type) {
              if (type === "read") {
                return kendo.stringify({
                  policyNo: data.policyNo || "",
                  organizationCode: window.currentUser && window.currentUser.orgCode,
                  page: data.page,
                  pageSize: data.pageSize
                });
              }
              return data;
            }
          },
          schema: {
            data: "data.rows",
            total: "data.total",
            model: {
              fields: {
                policyNo: { type: "string" },
                orgCode: { type: "string" },
                holderName: { type: "string" },
                status: { type: "string" }
              }
            }
          },
          serverPaging: true,
          pageSize: 20
        },
        columns: [
          { field: "policyNo", title: "保单号", width: 160 },
          { field: "orgCode", title: "机构", width: 100 },
          { field: "holderName", title: "投保单位" },
          { field: "status", title: "状态", width: 100 }
        ],
        pageable: true
      });
    }
  };
  window.PolicyQueryPage = policyQuery;
})(window, jQuery);
