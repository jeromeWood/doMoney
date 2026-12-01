package com.shop.policy.query.service;

import com.shop.policy.query.mapper.PolicyQueryMapper;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;

@Service
public class PolicyQueryService {
  private final PolicyQueryMapper policyQueryMapper;

  public PolicyQueryService(PolicyQueryMapper policyQueryMapper) {
    this.policyQueryMapper = policyQueryMapper;
  }

  public Map<String, Object> query(Map<String, Object> body) {
    Map<String, Object> params = new HashMap<String, Object>();
    params.put("policyNo", body.get("policyNo"));
    // FIX (DEMO-JIRA-1042): Kendo parameterMap 传 organizationCode，兼容 orgCode
    Object org = body.get("organizationCode");
    if (org == null) {
      org = body.get("orgCode");
    }
    params.put("orgCode", org);
    params.put("page", body.get("page"));
    params.put("pageSize", body.get("pageSize"));

    List<Map<String, Object>> rows = policyQueryMapper.selectPolicies(params);
    Map<String, Object> data = new HashMap<String, Object>();
    data.put("total", rows.size());
    data.put("rows", rows);
    return data;
  }
}
