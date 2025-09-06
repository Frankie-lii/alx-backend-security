#!/usr/bin/env python3
from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from .models import RequestLog, SuspiciousIP

SENSITIVE_PATHS = ['/admin', '/login']

@shared_task
def detect_suspicious_ips():
        """
            Task to detect suspicious IPs:
                - More than 100 requests/hour
                    - Accessing sensitive paths
                        """
                            one_hour_ago = timezone.now() - timedelta(hours=1)

                                # IPs with more than 100 requests in the past hour
                                    high_traffic_ips = (
                                                    RequestLog.objects
                                                            .filter(timestamp__gte=one_hour_ago)
                                                                    .values('ip_address')
                                                                            .annotate(request_count=models.Count('id'))
                                                                                    .filter(request_count__gt=100)
                                                                                        )

                                        for ip_data in high_traffic_ips:
                                                    ip = ip_data['ip_address']
                                                            reason = f"High request volume: {ip_data['request_count']} requests/hour"
                                                                    SuspiciousIP.objects.get_or_create(ip_address=ip, defaults={'reason': reason})

                                                                        # IPs accessing sensitive paths
                                                                            sensitive_access_ips = (
                                                                                            RequestLog.objects
                                                                                                    .filter(timestamp__gte=one_hour_ago, path__in=SENSITIVE_PATHS)
                                                                                                            .values('ip_address')
                                                                                                                    .distinct()
                                                                                                                        )

                                                                                for ip_data in sensitive_access_ips:
                                                                                            ip = ip_data['ip_address']
                                                                                                    reason = "Accessed sensitive path"
                                                                                                            SuspiciousIP.objects.get_or_create(ip_address=ip, defaults={'reason': reason})

