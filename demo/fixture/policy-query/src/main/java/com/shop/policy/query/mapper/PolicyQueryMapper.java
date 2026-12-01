package com.shop.policy.query.mapper;

import java.util.List;
import java.util.Map;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface PolicyQueryMapper {
  List<Map<String, Object>> selectPolicies(Map<String, Object> params);
}
