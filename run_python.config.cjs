// module.exports = {
//   apps : [
//   {
//     name:'icode49_api',
//      script: 'manage.py',
//      args: 'runserver 0.0.0.0:4545',
//      interpreter : "python" 
//   },
  
// ]
// }


module.exports = {
  apps : [
    {
      name: 'icode49_api',
      script: 'manage.py',
      args: 'runserver 0.0.0.0:4545 --noreload --nothreading',
      interpreter: 'python3',
      out_file: '/home/icode49_web/logs/icode49_api-out.log',
      error_file: '/home/icode49_web/logs/icode49_api-error.log',
      merge_logs: true,
      log_date_format: 'YYYY-MM-DD HH:mm:ss'
    }
  ]
}