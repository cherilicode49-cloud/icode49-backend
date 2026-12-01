module.exports = {
  apps: [
    {
      name: "icode49-api",
      script: "/home/icode49_web/api/envicode/bin/gunicorn",
      args: "icode49_site.wsgi:application --bind 127.0.0.1:4545",
      cwd: "/home/icode49_web/api/icode49_site",
      interpreter: "none",
      autorestart: true,
      watch: false,
      max_memory_restart: "1G",
      error_file: "/var/log/icode49-error.log",
      out_file: "/var/log/icode49-out.log",
      log_file: "/var/log/icode49-combined.log",
      time: true
    }
  ]
}
