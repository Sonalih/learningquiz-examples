package com.learningquiz.lunchbox.order;

import org.springframework.data.jpa.repository.JpaRepository;

public interface LunchOrderRepository extends JpaRepository<LunchOrder, Long> {
}
