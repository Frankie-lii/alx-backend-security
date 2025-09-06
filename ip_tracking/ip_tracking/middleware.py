#!/usr/bin/env python3
import datetime
from .models import RequestLog


class IPLoggingMiddleware:
        """
            Middleware to log IP address, timestamp, and path of each request.
                """

                    def __init__(self, get_response):
                                self.get_response = get_response

                                    def __call__(self, request):
                                                # Extract IP address (considering proxies)
                                                        ip_address = self.get_client_ip(request)
                                                                path = request.path
                                                                        timestamp = datetime.datetime.now()

                                                                                # Save log into database
                                                                                        RequestLog.objects.create(
                                                                                                            ip_address=ip_address,
                                                                                                                        path=path,
                                                                                                                                    timestamp=timestamp
                                                                                                                                            )

                                                                                                response = self.get_response(request)
                                                                                                        return response

                                                                                                        def get_client_ip(self, request):
                                                                                                                    """Extract real client IP, even if behind proxy/load balancer"""
                                                                                                                            x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
                                                                                                                                    if x_forwarded_for:
                                                                                                                                                    ip = x_forwarded_for.split(",")[0]
                                                                                                                                                            else:
                                                                                                                                                                            ip = request.META.get("REMOTE_ADDR")
                                                                                                                                                                                    return ip

