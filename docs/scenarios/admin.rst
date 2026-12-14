.. meta::
   :description: Python tools for systems administration and automation: Ansible, Fabric, Salt, pyinfra, and psutil.


######################
Systems Administration
######################

.. image:: /_static/photos/34435690580_3afec7d4cd_k_d.jpg

This page makes a recommendation first, then covers the alternatives:

- **To configure many servers and keep them in a known state, use**
  :ref:`Ansible <admin-ansible-ref>`.
- **To script a deployment or run commands over SSH, use**
  :ref:`Fabric <admin-fabric-ref>`.
- **To read CPU, memory, disk and process information, use**
  :ref:`psutil <admin-psutil-ref>`.

For small automation scripts on one machine, the standard library often
suffices: :mod:`subprocess` runs commands, :mod:`pathlib` and :mod:`shutil`
work with files, and :doc:`/writing/logging` records what happened.


.. _admin-ansible-ref:

*******
Ansible
*******

`Ansible <https://www.ansible.com/>`_ is an open source automation tool
written in Python. It needs no agent on the managed machines: it connects
over SSH and runs small Python programs there. Playbooks are Ansible's
configuration, deployment, and orchestration language, and are written in
YAML with Jinja for templating.

Install it as a tool with uv or pipx:

.. code-block:: console

    $ uv tool install --with-executables-from ansible-core ansible

Ansible requires an inventory file that describes the hosts to which it has
access. Here is an example inventory file, :file:`inventory.ini`:

.. code-block:: ini

    [webservers]
    web1.example.com
    web2.example.com

And a playbook, :file:`webservers.yml`, that makes sure nginx is installed and
running on every host in the group:

.. code-block:: yaml

    - hosts: webservers
      become: true
      tasks:
        - name: Install nginx
          ansible.builtin.package:
            name: nginx
            state: present

        - name: Start nginx
          ansible.builtin.service:
            name: nginx
            state: started
            enabled: true

To run the playbook:

.. code-block:: console

    $ ansible-playbook -i inventory.ini webservers.yml

Running it again changes nothing if the servers are already in that state,
so you can apply the same playbook safely as often as you like. For more
information, read the `Ansible documentation <https://docs.ansible.com/>`_.

Ansible is the recommended tool for configuration management.


.. _admin-fabric-ref:

******
Fabric
******

`Fabric <https://www.fabfile.org/>`_ is a library for running shell commands
on remote machines over SSH, from Python. Where Ansible describes the state a
server should be in, Fabric runs the steps you write, which suits
application-level tasks such as deployment.

Install Fabric:

.. code-block:: console

    $ pip install fabric

The following :file:`fabfile.py` creates two tasks. ``memory_usage`` prints
the memory usage on each machine, and ``deploy`` pulls the newest code,
installs its dependencies, and restarts the application:

.. code-block:: python

    from fabric import task


    @task
    def memory_usage(c):
        c.run("free -m")


    @task
    def deploy(c):
        with c.cd("/srv/myproject"):
            c.run("git pull")
            c.run("uv sync --locked")
            c.sudo("systemctl restart myproject")

Run a task against one or more hosts with ``-H``. Fabric turns underscores
in task names into dashes:

.. code-block:: console

    $ fab -H server1,server2 memory-usage
    $ fab -H server1,server2 deploy

Fabric 2 and later have a different API from Fabric 1. Examples that import
from ``fabric.api`` are written for the old version and won't run.

`Fabric Documentation <https://docs.fabfile.org/>`_

pyinfra
-------

`pyinfra <https://pyinfra.com/>`_ sits between Fabric and Ansible. Like
Ansible, it describes the state servers should be in and only changes what
differs, but you write the description in plain Python rather than YAML.


****
Salt
****

`Salt <https://saltproject.io/>`_ is an open source infrastructure management
tool.  It supports remote command execution from a central point (master host)
to multiple hosts (minions). It also supports system states which can be used
to configure multiple servers using simple template files.

Install Salt with the `official packages
<https://docs.saltproject.io/salt/install-guide/en/latest/>`_ for your
operating system, which bundle their own Python.

After configuring a master server and any number of minion hosts, we can run
arbitrary shell commands or use pre-built modules of complex commands on our
minions.

The following command lists all available minion hosts, using the ping module.

.. code-block:: console

    $ salt '*' test.ping

The host filtering is accomplished by matching the minion id
or using the grains system. The
`grains <https://docs.saltproject.io/en/latest/topics/grains/index.html>`_
system uses static host information like the operating system version or the
CPU architecture to provide a host taxonomy for the Salt modules.

The following command lists all available minions running CentOS using the
grains system:

.. code-block:: console

    $ salt -G 'os:CentOS' test.ping

Salt also provides a state system. States can be used to configure the minion
hosts.

For example, when a minion host is ordered to read the following state file,
it will install and start the Apache server:

.. code-block:: yaml

    apache:
      pkg:
        - installed
      service:
        - running
        - enable: True
        - require:
          - pkg: apache

State files can be written using YAML, the Jinja2 template system, or pure Python.

`Salt Documentation <https://docs.saltproject.io/>`_



.. _admin-psutil-ref:

******
psutil
******

`psutil <https://github.com/giampaolo/psutil/>`_ is a cross-platform interface
to system information such as CPU, memory, disks, network, users, and
processes. It provides in Python what tools like ``top``, ``ps``, ``df`` and
``netstat`` show on the command line:

.. code-block:: python

    import psutil

    print(f"CPU: {psutil.cpu_percent(interval=1)}%")
    print(f"Memory: {psutil.virtual_memory().percent}%")
    print(f"Disk: {psutil.disk_usage('/').percent}%")

    for proc in psutil.process_iter(["pid", "name", "memory_percent"]):
        if (proc.info["memory_percent"] or 0) > 5:
            print(proc.info)

A full terminal application like a widely extended top is `Glances
<https://github.com/nicolargo/glances/>`_, which is based on psutil and has
the ability for client-server monitoring.

Older guides also cover Chef, Puppet, and Buildout. Chef and Puppet are
configuration management tools written in and for Ruby, and Buildout was a
build tool for Python projects that modern packaging replaced. For Python
users, Ansible covers the same ground.
