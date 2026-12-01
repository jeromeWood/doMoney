package com.shop.policy.query.api;

import com.shop.policy.query.service.PolicyQueryService;
import java.util.HashMap;
import java.util.Map;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/policy")
public class PolicyQueryController {
  private final PolicyQueryService policyQueryService;

  public PolicyQueryController(PolicyQueryService policyQueryService) {
    this.policyQueryService = policyQueryService;
  }

  @PostMapping("/query")
  public Map<String, Object> query(@RequestBody Map<String, Object> body) {
    Map<String, Object> result = new HashMap<String, Object>();
    result.put("code", 0);
    result.put("data", policyQueryService.query(body));
    return result;
  }
}
